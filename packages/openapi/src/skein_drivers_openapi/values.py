"""The arguments of a capability as the parts of a request (docs/openapi.md · Arguments)."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from typing import Any
from urllib.parse import quote

from skein_drivers_openapi.errors import unsent

Pairs = list[tuple[str, str]]
SEPARATORS = {"query.csv": ",", "query.ssv": " ", "query.pipes": "|"}
DOTS = {".", ".."}


def text(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, dict | list | tuple):
        return json.dumps(value)
    return str(value)


def path_value(name: str, value: Any) -> str:
    """The value as one part of a path. It can never change which operation is meant."""
    found = ",".join(map(text, value)) if isinstance(value, list | tuple) else text(value)
    if value is None or not found or found in DOTS:
        raise unsent(f"{name} cannot be {found!r} in a path")
    return quote(found, safe="")


def path_parts(name: str, value: Any) -> str:
    """The value as several parts of a path: each `/` stays, and one at the end too. No part
    is empty or a dot, so the value stays below the place where it stands."""
    found = text(value)
    end = "/" if found.endswith("/") else ""
    return "/".join(path_value(name, part) for part in found.removesuffix("/").split("/")) + end


def header_value(name: str, value: Any) -> str:
    found = ",".join(map(text, value)) if isinstance(value, list | tuple) else text(value)
    if not (found.isascii() and found.isprintable()):
        raise unsent(f"{name} holds a character no header may have")
    return found


def query(name: str, value: Any, style: str = "query") -> Pairs:
    """The value in the style of the description (`query` is `form`, exploded)."""
    if style == "query.json":
        return [(name, json.dumps(value))]
    if isinstance(value, dict):
        if style == "query.deep":
            return [
                (f"{name}[{key}]", text(one))
                for key, item in value.items()
                for one in (item if isinstance(item, list | tuple) else [item])
            ]
        if style == "query":
            return [pair for key, item in value.items() for pair in query(key, item)]
        value = [part for pair in value.items() for part in pair]
    if isinstance(value, list | tuple):
        if style in SEPARATORS:
            return [(name, SEPARATORS[style].join(map(text, value)))]
        return [(name, text(item)) for item in value]
    return [(name, text(value))]


def pairs(params: Mapping[str, Any] | None) -> Pairs:
    """The query of a raw call. A parameter that is None is not sent."""
    given = {name: value for name, value in (params or {}).items() if value is not None}
    return [pair for name, value in given.items() for pair in query(name, value)]


def normal_path(path: str) -> tuple[str, list[int]]:
    """A path as a server may well read it, to match a rule against: `%XX` decoded once,
    repeated `/` counted as one, and a `/` first. Beside it, for every character, where it
    begins in `path`. Capitals are kept: the rule ignores them."""
    text, starts = ["/"], [0]
    for unit in re.finditer("%[0-9A-Fa-f]{2}|.", path, re.DOTALL):
        found = unit[0]
        char = chr(int(found[1:], 16)) if len(found) == 3 else found
        if char != "/" or text[-1] != "/":
            text.append(char)
            starts.append(unit.start())
    return "".join(text), starts


def raw_path(path: str) -> str:
    """The path of a raw call: below `base_url`, and nothing but a path."""
    parts = re.sub("%2e", ".", path, flags=re.IGNORECASE).split("/")
    if not path.startswith("/") or "?" in path or "#" in path or DOTS & set(parts):
        raise unsent(
            f"{path!r} is not a path below base_url: it starts with / and has no .., ? or #; "
            "the query goes in params"
        )
    return path
