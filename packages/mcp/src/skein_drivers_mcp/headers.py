"""Headers of a request over HTTP: the secret ones of a binding, and the arguments that a tool
wants as headers (`x-mcp-header` in its `inputSchema`)."""

from __future__ import annotations

import base64
import re
from collections.abc import Iterator
from typing import Any

MARK = "x-mcp-header"
TOKEN = re.compile(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+")
SAFE_INTEGER = 2**53 - 1
OWN = ("accept", "content-type", "content-length", "host", "connection", "transfer-encoding")
VALUES = ("enum", "const", "default", "examples")  # these hold data, not schemas
NAMED = ("$defs", "definitions", "patternProperties", "dependentSchemas")

Path = tuple[str, ...]


def parsed(text: str) -> dict[str, str]:
    """The headers of a text with one `Name: value` on each line. An error never shows a value."""
    found: dict[str, str] = {}
    for number, line in enumerate(filter(None, map(str.strip, text.splitlines())), 1):
        name, colon, value = line.partition(":")
        value = value.strip()
        if not colon or not TOKEN.fullmatch(name) or not value:
            raise ValueError(f"headers: line {number} is not `Name: value`")
        if not (value.isascii() and value.isprintable()):
            raise ValueError(f"headers: {name} holds a character that no header may have")
        if name.lower() in OWN or name.lower().startswith("mcp-"):
            raise ValueError(f"headers: {name} is set by the driver")
        if name.lower() in map(str.lower, found):
            raise ValueError(f"headers: {name} is there twice")
        found[name] = value
    if not found:
        raise ValueError("headers holds no header; McpClient is the client without them")
    return found


def encoded(value: Any) -> str:
    """A value as the text of a header. A text that a header cannot hold goes as base64."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        if abs(value) > SAFE_INTEGER:
            raise ValueError(f"the number {value} is too large for a header")
        return str(value)
    if not isinstance(value, str):
        raise ValueError(f"a header holds a text, an integer or true and false, not {value!r:.40}")
    plain = all(char == "\t" or " " <= char <= "~" for char in value) and value == value.strip()
    if plain and not (value.startswith("=?base64?") and value.endswith("?=")):
        return value
    raw = value.encode(errors="surrogatepass")
    return f"=?base64?{base64.b64encode(raw).decode()}?="


def mirrored(schema: Any) -> dict[Path, str]:
    """Which arguments go into which header. Raises `ValueError` for a mark that the protocol
    does not allow; such a tool must not be used."""
    found: dict[Path, str] = {}
    for path, node in _marks(schema, ()):
        name = node[MARK]
        if not path:
            raise ValueError("a header for something that is not a plain property")
        if not isinstance(name, str) or not TOKEN.fullmatch(name):
            raise ValueError(f"{name!r:.40} is not the name of a header")
        kinds = node.get("type")
        kinds = [kind for kind in (kinds if isinstance(kinds, list) else [kinds]) if kind != "null"]
        if not kinds or any(kind not in ("string", "integer", "boolean") for kind in kinds):
            raise ValueError(f"the header {name} is for a value that is no text or integer")
        if name.lower() in map(str.lower, found.values()):
            raise ValueError(f"two values for the header {name}")
        found[path] = name
    return found


def _marks(node: Any, path: Path | None) -> Iterator[tuple[Path, dict[str, Any]]]:
    """Every schema with a mark, and its path of properties; an empty path when it is reached
    in another way."""
    if isinstance(node, list):
        for item in node:
            yield from _marks(item, None)
    if not isinstance(node, dict):
        return
    if MARK in node:
        yield path or (), node
    for key, value in node.items():
        if key == "properties" and isinstance(value, dict):
            for name, item in value.items():
                yield from _marks(item, None if path is None else (*path, name))
        elif key in NAMED and isinstance(value, dict):
            yield from _marks(list(value.values()), None)
        elif key not in VALUES and key != MARK:
            yield from _marks(value, None)


def values_at(paths: dict[Path, str], arguments: Any) -> dict[str, str]:
    """The headers of one call. An argument that is absent or null has none."""
    found: dict[str, str] = {}
    for path, name in paths.items():
        value = arguments
        for part in path:
            value = value.get(part) if isinstance(value, dict) else None
        if value is not None:
            found[f"Mcp-Param-{name}"] = encoded(value)
    return found
