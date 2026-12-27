"""The names of capabilities and arguments, by a rule that gives the same names every time
(docs/openapi.md · Names)."""

from __future__ import annotations

import inspect
import keyword
import re
from collections import Counter
from collections.abc import Sequence

from skein_drivers_openapi.driver import OpenApiDriver
from skein_drivers_openapi.methods import GRAPHQL, RAW
from skein_drivers_openapi.scripted import ScriptedOpenApi

# Used in the body of a generated class: a method of that name would hide it.
USED = {"str", "int", "float", "bool", "bytes", "list", "dict", "capability"}
PREFIX = re.compile(r"^(/api)?(/v\d+)?(?=/)")  # what every path of a service starts with
SELF = {"self", "body"}


def snake(text: str) -> str:
    """`getHTTPPage`, `get-http/page` and `Get HTTP page` are all `get_http_page`."""
    text = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", text)
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", text)
    return "_".join(re.findall(r"[a-z0-9]+", text.lower()))


def _taken() -> set[str]:
    """The names a driver uses itself."""
    both = {*OpenApiDriver.__mro__, *ScriptedOpenApi.__mro__}
    own = {name for base in both for name in inspect.get_annotations(base)}
    return own | set(dir(OpenApiDriver)) | set(dir(ScriptedOpenApi)) | {*RAW, *GRAPHQL} | USED


def capability_names(
    operations: Sequence[tuple[str, str, str]], by_path: bool = False
) -> list[str]:
    """The name of each operation, given as id, method and path. It comes from the id. An
    operation without one, or whose id gives the same name as another id, is named after its
    method and path. A name that is taken gets `_op`.

    With `by_path` the ids are not used: `GET /api/v4/projects/{id}/issues/{iid}` is
    `get_projects_issues_by_iid`. The start `/api/v4` and the values inside the path are left
    out; two operations that then have one name keep every value."""
    if by_path:
        # GitLab has `/groups/{id}/epics` and `/groups/{id}/-/epics`.
        operations = [
            ("", method, PREFIX.sub("", path).replace("/-/", "/dash/"))
            for _, method, path in operations
        ]
    places = [snake(f"{method.lower()} {_by(path)}") for _, method, path in operations]
    ids = [
        snake(f"{method} {_short(path)}") if by_path else snake(identifier)
        for identifier, method, path in operations
    ]
    count = Counter(ids)
    names = [i if i and count[i] == 1 else p for i, p in zip(ids, places, strict=True)]
    taken = _taken()
    names = [f"op_{n}" if n[0].isdigit() else n for n in names]
    names = [f"{n}_op" if n in taken or keyword.iskeyword(n) else n for n in names]
    # What is still the same gets a number, by path and method and not by place in the file.
    order = sorted(range(len(names)), key=lambda i: (operations[i][2], operations[i][1]))
    used: set[str] = set()
    for index in order:
        names[index] = _free(names[index], used)
    return names


def argument_names(places: Sequence[Sequence[str]]) -> list[str]:
    """The name of each argument, given as where it goes and its name there. One that Python
    does not allow gets `_`; the second of two gets where it goes."""
    used: set[str] = set()
    found = []
    for where, wire in places:
        name = snake(wire) or "value"
        name = f"arg_{name}" if name[0].isdigit() else name
        name = f"{name}_" if keyword.iskeyword(name) or name in SELF else name
        if name in used:
            name = f"{name.rstrip('_')}_{where.partition('.')[0]}"
        found.append(_free(name, used))
    return found


def _short(path: str) -> str:
    """`/pets/{petId}/toys/{toyId}` is `pets toys by toyId`."""
    start, _, last = path.rstrip("/").rpartition("/")
    start = re.sub(r"{[^{}]*}", " ", start).replace("/dash", " ")
    return f"{start} {_by(last)}"


def _by(path: str) -> str:
    """`/pets/{petId}` is `pets by petId`."""
    return path.replace("{", " by ").replace("}", " ")


def _free(name: str, used: set[str]) -> str:
    number, free = 1, name
    while free in used:
        number += 1
        free = f"{name}_{number}"
    used.add(free)
    return free
