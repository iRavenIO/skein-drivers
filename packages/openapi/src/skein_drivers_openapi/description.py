"""Reads a Swagger 2.0 or OpenAPI 3.x description into a list of operations (docs/openapi.md)."""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import unquote

import yaml

from skein_drivers_openapi.names import argument_names, snake
from skein_drivers_openapi.swagger import PROBLEM, upgrade

METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
SIMPLE = {"string": "str", "integer": "int", "number": "float", "boolean": "bool"}
OBJECT, ANY, BYTES = "dict[str, Any]", "Any", "bytes | str"
JSON, OCTETS = "application/json", "application/octet-stream"
FORMS = ("multipart/form-data", "application/x-www-form-urlencoded")
IGNORED = {"accept", "content-type", "authorization"}  # headers the standard says to ignore
# A part that a request may leave out, as GitLab writes it: `/groups/{id}/(-/)epics`.
OPTIONAL = re.compile(r"\([^(){}]*/\)")
MAX_DEPTH = 6  # a schema may refer to itself


class DescriptionError(ValueError):
    """The description cannot be used; the message says why."""


@dataclass(frozen=True)
class Argument:
    name: str
    hint: str
    required: bool
    place: str  # where it goes and its name there, such as `query.csv ids`; empty: the body


@dataclass(frozen=True)
class Operation:
    id: str
    tags: tuple[str, ...]
    method: str
    path: str
    summary: str
    arguments: tuple[Argument, ...]
    media: str  # of the body; empty: no body
    server: str  # when it is not the one of the description
    answer: Any  # an empty value of the kind it answers with
    problem: str = ""  # why the runtime cannot send it; empty: it can


@dataclass(frozen=True)
class Description:
    title: str
    version: str
    server: str
    operations: list[Operation] = field(default_factory=list)


try:
    from yaml import CSafeLoader as _Safe  # six times as fast; a description can have 5 MB
except ImportError:  # PyYAML was built without libyaml
    from yaml import SafeLoader as _Safe  # type: ignore[assignment]


class _Loader(_Safe):
    """YAML with the values JSON has: a date stays a text, and `on` is not a boolean."""


_Loader.yaml_implicit_resolvers = {}
for _tag, _pattern, _first in (
    ("bool", r"true|True|TRUE|false|False|FALSE", "tTfF"),
    ("null", r"~|null|Null|NULL|", ["~", "n", "N", ""]),
    ("int", r"[-+]?[0-9]+", "-+0123456789"),
    ("float", r"[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?", "-+.0123456789"),
    ("merge", r"<<", "<"),
):
    _Loader.add_implicit_resolver(
        f"tag:yaml.org,2002:{_tag}", re.compile(rf"^(?:{_pattern})$"), list(_first)
    )


def read(data: bytes) -> Description:
    try:
        text = data.decode("utf-8-sig")
        given = json.loads(text) if text.lstrip()[:1] in "{[" else yaml.load(text, _Loader)
    except (ValueError, yaml.YAMLError) as error:
        raise DescriptionError(f"it is not JSON or YAML: {error}") from None
    found = given if isinstance(given, dict) else {}
    if str(found.get("swagger")) == "2.0":
        return _Reader(upgrade(found, _Reader(found)._resolve)).description()
    if not re.match(r"3\.[012](\.|$)", str(found.get("openapi"))):
        raise DescriptionError("it does not say that it is Swagger 2.0, or OpenAPI 3.0, 3.1 or 3.2")
    return _Reader(found).description()


def line(text: Any) -> str:
    """Any text of the description on one line, without characters nobody can see."""
    return " ".join("".join(c if c.isprintable() else " " for c in str(text or "")).split())


class _Reader:
    def __init__(self, given: dict[str, Any]) -> None:
        self.given = given
        self.server = _server(given) or ""
        self.newest = str(given.get("openapi")).startswith("3.2")

    def description(self) -> Description:
        info = self.given.get("info") or {}
        operations = [self._operation(*found) for found in self._each()]
        return Description(
            line(info.get("title")), line(info.get("version")), self.server, operations
        )

    def _each(self) -> Iterator[tuple[str, str, dict[str, Any], Any]]:
        for key, found in (self.given.get("paths") or {}).items():
            # A key of `x-ms-paths` says after its `?` only what tells two operations apart.
            path = key.partition("?")[0]
            if str(path).startswith("/"):
                item = self._resolve(found)
                path = OPTIONAL.sub("", path)
                known = (*METHODS, "query") if self.newest else METHODS
                yield from ((path, m.upper(), item, item[m]) for m in item if m in known)
                if self.newest:
                    # Kept as written: in `additionalOperations` the case of a method counts.
                    for method, one in (item.get("additionalOperations") or {}).items():
                        why = f"the runtime does not know the method {line(method)}"
                        yield path, str(method), item, {**(one or {}), PROBLEM: why}

    def _resolve(self, node: Any) -> dict[str, Any]:
        """The object a `$ref` stands for. What stands beside the `$ref` wins, as 3.1 says."""
        beside: dict[str, Any] = {}
        seen: set[str] = set()
        while isinstance(node, dict) and "$ref" in node:
            address = str(node["$ref"])
            if address in seen:
                raise DescriptionError(f"{address} refers to itself")
            seen.add(address)
            beside = {k: v for k, v in node.items() if k != "$ref"} | beside
            node = self._target(address)
        return {**(node if isinstance(node, dict) else {}), **beside}

    def _target(self, address: str) -> Any:
        if not address.startswith("#/"):
            raise DescriptionError(f"{address} is in another file: bundle the description first")
        found: Any = self.given
        for part in address[2:].split("/"):
            name = unquote(part).replace("~1", "/").replace("~0", "~")
            if isinstance(found, list) and name.isdecimal() and int(name) < len(found):
                found = found[int(name)]
            elif isinstance(found, dict) and name in found:
                found = found[name]
            else:
                raise DescriptionError(f"{address} is not in the description")
        return found

    # ---- one operation --------------------------------------------------------------------

    def _operation(
        self, path: str, method: str, item: dict[str, Any], given: dict[str, Any]
    ) -> Operation:
        given = given or {}
        found: dict[tuple[str, str], dict[str, Any]] = {}
        for raw in [*(item.get("parameters") or []), *(given.get("parameters") or [])]:
            parameter = self._resolve(raw)
            found[(str(parameter.get("in")), str(parameter.get("name")))] = parameter
        in_path = list(dict.fromkeys(re.findall(r"\{([^{}]+)\}", path)))
        places = [
            (f"path {name}", self._hint_of(found.get(("path", name), {})), True) for name in in_path
        ]
        for (where, name), parameter in found.items():
            required = bool(parameter.get("required"))
            if where == "query":
                style = _style(parameter)
                places.append((f"{style} {name}", self._hint_of(parameter), required))
            elif where == "header" and name.lower() not in IGNORED:
                places.append((f"header {name}", self._hint_of(parameter), required))
        names = argument_names([place.split(" ", 1) for place, _, _ in places])
        arguments = [Argument(n, h, r, p) for n, (p, h, r) in zip(names, places, strict=True)]
        media, body = self._body(given)
        if body is not None:
            arguments.append(body)
        server = _server(given) or _server(item) or ""
        return Operation(
            id=str(given.get("operationId") or ""),
            tags=tuple(line(tag) for tag in given.get("tags") or []),
            method=method,
            path=path,
            summary=_summary(given),
            # A required argument comes first; the sort keeps the order of the others.
            arguments=tuple(sorted(arguments, key=lambda argument: not argument.required)),
            media=media,
            server=server if server != self.server else "",
            answer=self._answer(given.get("responses") or {}),
            problem=self._problem(given, found),
        )

    def _problem(self, given: dict[str, Any], found: dict[tuple[str, str], Any]) -> str:
        if given.get(PROBLEM):
            return str(given[PROBLEM])
        if any(where == "querystring" for where, _ in found):
            return "it has a parameter in querystring, which the runtime cannot write"
        return ""

    def _body(self, given: dict[str, Any]) -> tuple[str, Argument | None]:
        body = self._resolve(given.get("requestBody"))
        content = {k.partition(";")[0].strip().lower(): v for k, v in _content(body).items()}
        if not content:
            return "", None
        json_like = [m for m in content if m == JSON or m.endswith("+json")]
        media = next(iter([*json_like, *(m for m in FORMS if m in content), *content]))
        hint = OBJECT if media in FORMS else BYTES
        if media in json_like:
            hint = self._hint(self._resolve(content[media]).get("schema"))
        sent = OCTETS if "*" in media else media
        return sent, Argument("body", hint, bool(body.get("required")), "")

    def _answer(self, responses: dict[Any, Any]) -> Any:
        """An empty value of the kind that the first good answer has."""
        good = [r for status, r in responses.items() if str(status).startswith("2")]
        for response in good[:1]:
            for media, given in _content(self._resolve(response)).items():
                if "json" in media:
                    hint = self._hint(self._resolve(given).get("schema"))
                    return [] if hint.startswith("list") else {} if hint == OBJECT else None
        return None

    # ---- types ----------------------------------------------------------------------------

    def _hint_of(self, parameter: dict[str, Any]) -> str:
        schema = parameter.get("schema")
        if schema is None:
            given = (self._resolve(v) for v in _content(parameter).values())
            schema = next((v.get("schema") for v in given if v), None)
        # A parameter nobody describes is a text, as it is in the address.
        return self._hint(schema) if schema else "str"

    def _hint(self, schema: Any) -> str:
        found = list(dict.fromkeys(self._hints(schema, 0)))
        return ANY if ANY in found or not found else " | ".join(found)

    def _hints(self, given: Any, depth: int) -> list[str]:
        """The Python types of a schema. None is left out: it means "not given"."""
        if depth > MAX_DEPTH or not isinstance(given, dict):
            return [ANY]
        schema = self._resolve(given)
        kinds = schema.get("type")
        if kinds is None:
            for name in ("oneOf", "anyOf"):
                if schema.get(name):
                    return [h for one in schema[name] for h in self._hints(one, depth + 1)]
            for one in schema.get("allOf") or []:
                hints = self._hints(one, depth + 1)
                if ANY not in hints:
                    return hints
            if "properties" in schema or "additionalProperties" in schema:
                return [OBJECT]
            if "enum" in schema and all(isinstance(v, str) for v in schema["enum"]):
                return ["str"]
            return [ANY] if "items" not in schema else [self._list(schema, depth)]
        found = []
        for kind in kinds if isinstance(kinds, list) else [kinds]:
            if kind == "array":
                found.append(self._list(schema, depth))
            elif kind != "null":
                found.append(OBJECT if kind == "object" else SIMPLE.get(kind, ANY))
        return found

    def _list(self, schema: dict[str, Any], depth: int) -> str:
        items = list(dict.fromkeys(self._hints(schema.get("items"), depth + 1)))
        return f"list[{ANY if ANY in items or not items else ' | '.join(items)}]"


def _content(given: dict[str, Any]) -> dict[str, Any]:
    found = given.get("content")
    return found if isinstance(found, dict) else {}


def _style(parameter: dict[str, Any]) -> str:
    """How a parameter is written in the query; `skein_drivers_openapi.values` reads it."""
    if "schema" not in parameter and _content(parameter):
        return "query.json"
    style = parameter.get("style", "form")
    if style == "deepObject":
        return "query.deep"
    if parameter.get("explode", style == "form"):
        return "query"
    return {"spaceDelimited": "query.ssv", "pipeDelimited": "query.pipes"}.get(style, "query.csv")


def _server(given: dict[str, Any]) -> str | None:
    """The first server, with the default of each variable, when it is a whole address."""
    for server in given.get("servers") or []:
        url = str(server.get("url") or "")
        for name, variable in (server.get("variables") or {}).items():
            url = url.replace(f"{{{name}}}", str(variable.get("default", "")))
        return line(url).rstrip("/") if re.match(r"https?://", url) else None
    return None


def _summary(given: dict[str, Any]) -> str:
    """One sentence about the operation."""
    text = line(given.get("summary"))
    if not text:
        text = re.split(r"(?<=[.!?])\s", line(given.get("description")))[0]
    if not text:
        text = snake(str(given.get("operationId") or "")).replace("_", " ").capitalize()
    text = text or "One operation"
    text = text if text[-1] in ".!?" else f"{text}."
    return f"{text} Deprecated." if given.get("deprecated") else text
