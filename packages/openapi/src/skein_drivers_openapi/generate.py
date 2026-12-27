"""Make a driver from an OpenAPI description:

    python -m skein_drivers_openapi.generate <description> --package <dir> --name <driver>

It writes the contract (`generated.py`), a script for a fake (`fixtures/<class>.yaml`), the
description and where it came from (`vendor/`). The same input gives the same files."""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
import textwrap
from collections.abc import Sequence
from dataclasses import dataclass, replace
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any, NoReturn

import yaml
from skein import look

from skein_drivers_openapi.description import (
    Description,
    DescriptionError,
    Operation,
    line,
    read,
)
from skein_drivers_openapi.methods import DOWNLOAD, GRAPHQL, RAW, flag_of
from skein_drivers_openapi.names import capability_names

WIDTH = 88
UNKNOWN = "not given"
TAKEN = ("Any", "ClassVar", "Driver")
FLAGS = {"read_only": "read_only=True", "idempotent": "idempotent=True", "": ""}
Named = list[tuple[str, Operation]]


@dataclass(frozen=True)
class Choice:
    """What a person decided about the driver; kept in `vendor/VERSION`."""

    name: str
    cls: str
    urls: tuple[str, ...]  # one for each file
    fetched: str
    only: tuple[str, ...]
    skip: tuple[str, ...]
    graphql: str
    names: str
    unsafe: tuple[str, ...]
    headers: tuple[str, ...]
    queries: tuple[str, ...]
    prefix: str


class Arguments(argparse.ArgumentParser):
    """A mistake in the arguments is a failure like every other."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.color = False  # Python 3.14 would write escape codes of its own

    def error(self, message: str) -> NoReturn:
        look.failure(
            f"{self.prog}: error: {message}",
            "The generator cannot read its arguments.",
            f"See what it takes: {self.prog} --help",
        )
        self.exit(2)


def main(argv: Sequence[str] | None = None) -> int:
    parser = Arguments(
        prog="python -m skein_drivers_openapi.generate",
        description="Make a driver from a Swagger 2.0 or OpenAPI 3.x description.",
    )
    parser.add_argument(
        "description", type=Path, nargs="+", help="the file, JSON or YAML; several make one"
    )
    parser.add_argument("--package", type=Path, required=True, help="the folder of the package")
    parser.add_argument("--name", required=True, help="the driver's name, such as github")
    parser.add_argument("--class", dest="cls", help="the class, if not the name in capitals")
    parser.add_argument(
        "--url", action="append", help="where the description came from; one for each file"
    )
    parser.add_argument("--fetched", help="the day it was fetched, such as 2026-12-23")
    chosen = "a tag, an operationId or a name; may hold * and may be given more than once"
    parser.add_argument("--only", action="append", help=f"keep only these: {chosen}")
    parser.add_argument("--skip", action="append", help=f"leave these out: {chosen}")
    parser.add_argument(
        "--unsafe",
        action="append",
        help="not safe to repeat, whatever the method says: an operationId or a name; may hold *",
    )
    parser.add_argument(
        "--header",
        action="append",
        help="a header that the driver sends itself, so it is no argument; may be given more",
    )
    parser.add_argument(
        "--query",
        action="append",
        help="a query parameter that the driver sends itself, so it is no argument",
    )
    parser.add_argument("--prefix", help="what stands before every path, such as /wiki/api/v2")
    parser.add_argument(
        "--names",
        choices=("id", "path"),
        help="name the operations after their operationId (as usual) or their method and path",
    )
    parser.add_argument("--graphql", help="the path of GraphQL, if the service has it: /graphql")
    given = parser.parse_args(argv)
    try:
        count = generate(given)
    except DescriptionError as error:
        look.failure(
            str(error),
            "Nothing was written: a driver is made whole or not at all.",
            "Correct the description or the options, then run the command again.",
            place=", ".join(map(str, given.description)),
        )
        return 1
    except OSError as error:
        look.failure(
            str(error),
            "The generator cannot read or write a file that it needs.",
            "Check the paths and the rights to them, then run the command again.",
            place=", ".join(map(str, given.description)),
        )
        return 1
    look.say("ok", f"{given.package}: {count} operations")
    return 0


def generate(given: argparse.Namespace) -> int:
    if len({path.name for path in given.description}) < len(given.description):
        raise DescriptionError("two files have one name, and vendor/ holds them by their names")
    files_given = [(path.name, path.read_bytes()) for path in given.description]
    digests = [hashlib.sha256(data).hexdigest() for _, data in files_given]
    vendor = given.package / "vendor"
    choice = _choice(given, _stored(vendor / "VERSION"), digests)
    parts = [read(data) for _, data in files_given]
    if len({part.server for part in parts}) > 1:
        raise DescriptionError("the descriptions name different servers: they are not one service")
    description = Description(
        ", ".join(part.title for part in parts),
        parts[0].version,
        parts[0].server,
        [operation for part in parts for operation in part.operations],
    )
    marked = _unsafe(description.operations, choice)
    operations = _without(_chosen(description.operations, choice), choice)
    source = _format(_module(description, choice, operations, marked))
    answers = {name: operation.answer for name, operation in operations}
    answers |= dict.fromkeys([*RAW, DOWNLOAD]) | {"api_head": {"status": 200, "headers": {}}}
    answers |= dict.fromkeys(GRAPHQL, {}) if choice.graphql else {}
    # Nothing is written before everything was made.
    files = {
        given.package / "src" / f"skein_drivers_{choice.name}" / "generated.py": source.encode(),
        given.package / "fixtures" / f"{choice.cls.lower()}.yaml": _script(choice, answers),
        **{vendor / name: data for name, data in files_given},
        vendor / "VERSION": _version([name for name, _ in files_given], digests, parts, choice),
    }
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return len(operations)


# ---- what to make -------------------------------------------------------------------------


def _stored(path: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    if path.is_file():
        for text in path.read_text(encoding="utf-8").splitlines():
            key, _, value = text.partition(": ")
            found.setdefault(key, []).append(value)
    return found


def _choice(given: argparse.Namespace, stored: dict[str, list[str]], digests: list[str]) -> Choice:
    """What the command says; for the rest what `vendor/VERSION` says. Where a description
    came from belongs to that file only."""
    if not re.fullmatch(r"[a-z][a-z0-9_]*", given.name):
        raise DescriptionError(f"{given.name!r} is no driver name: use a-z, 0-9 and _")
    same = stored.get("driver") == [given.name]
    camel = "".join(part.capitalize() for part in given.name.split("_"))
    cls = given.cls or (stored["class"][0] if same and "class" in stored else camel)
    if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", cls) or cls in TAKEN:
        raise DescriptionError(f"{cls!r} cannot be the name of the class; give --class")
    graphql = line(given.graphql) or stored.get("graphql", [""])[0]
    if graphql and not re.fullmatch(r"(/[A-Za-z0-9._~-]+)+", graphql):
        raise DescriptionError(f"{graphql!r} is no path: --graphql takes one such as /graphql")
    prefix = line(given.prefix) or stored.get("prefix", [""])[0]
    if prefix and not re.fullmatch(r"(/[A-Za-z0-9._~-]+)+", prefix):
        raise DescriptionError(f"{prefix!r} is no path: --prefix takes one such as /api/v2")
    source = stored if stored.get("sha256") == digests else {}
    urls = tuple(map(line, given.url or source.get("url", [UNKNOWN] * len(digests))))
    if len(urls) != len(digests):
        raise DescriptionError("give --url once for each description")
    return Choice(
        name=given.name,
        cls=cls,
        urls=urls,
        fetched=line(given.fetched) or source.get("fetched", [UNKNOWN])[0],
        only=tuple(map(line, given.only or stored.get("only", []))),
        skip=tuple(map(line, given.skip or stored.get("skip", []))),
        graphql=graphql,
        names=given.names or stored.get("names", ["id"])[0],
        unsafe=tuple(map(line, given.unsafe or stored.get("unsafe", []))),
        headers=tuple(map(line, given.header or stored.get("header", []))),
        queries=tuple(map(line, given.query or stored.get("query", []))),
        prefix=prefix,
    )


def _without(operations: Named, choice: Choice) -> Named:
    """The operations without the arguments that the driver sends itself."""
    wanted = [("header", name) for name in choice.headers]
    wanted += [("query", name) for name in choice.queries]

    def sent(place: str) -> str:
        """Where an argument goes and its name there, without the style: `query.csv ids`."""
        where, _, name = place.partition(" ")
        return f"{where.partition('.')[0]} {name}".lower()

    found = {sent(one.place) for _, operation in operations for one in operation.arguments}
    for where, name in wanted:
        if f"{where} {name}".lower() not in found:
            raise DescriptionError(f"--{where} {name}: no operation has it")
    places = {f"{where} {name}".lower() for where, name in wanted}
    return [
        (
            name,
            replace(one, arguments=tuple(a for a in one.arguments if sent(a.place) not in places)),
        )
        for name, one in operations
    ]


def _named(operations: list[Operation], choice: Choice) -> Named:
    """Every operation with its name. The names come from the whole description, so another
    choice does not change them."""
    every = [(one.id, one.method, one.path) for one in operations]
    names = capability_names(every, by_path=choice.names == "path")
    return list(zip(names, operations, strict=True))


def _unsafe(operations: list[Operation], choice: Choice) -> Named:
    """The operations whose flag `--unsafe` takes away, left out ones too: the raw calls
    refuse their paths. Every pattern takes at least one flag away."""
    found: dict[str, Operation] = {}
    for pattern in choice.unsafe:
        hits = [
            (name, one)
            for name, one in _named(operations, choice)
            if fnmatchcase(name, pattern) or fnmatchcase(one.id, pattern)
        ]
        if not hits:
            raise DescriptionError(f"--unsafe {pattern}: no operation fits")
        for name, one in hits:
            if not flag_of(one.method):
                raise DescriptionError(
                    f"--unsafe {pattern}: {one.method} {line(one.path)} has no flag to take away"
                )
            found[name] = one
    return list(found.items())


def _chosen(operations: list[Operation], choice: Choice) -> Named:
    """The operations to write, with their names."""

    def matches(name: str, operation: Operation, patterns: tuple[str, ...]) -> bool:
        known = (name, operation.id, *operation.tags)
        return any(fnmatchcase(text, pattern) for text in known for pattern in patterns)

    found = [
        (name, operation)
        for name, operation in _named(operations, choice)
        if (not choice.only or matches(name, operation, choice.only))
        and not matches(name, operation, choice.skip)
    ]
    for _, one in found:
        if one.problem:
            raise DescriptionError(
                f"{one.method} {line(one.path)}: {one.problem}. Leave it out with --skip."
            )
    if not found:
        raise DescriptionError("there is no operation to write")
    return found


# ---- the files ----------------------------------------------------------------------------


def _module(description: Description, choice: Choice, operations: Named, marked: Named) -> str:
    unsafe = {name for name, _ in marked}
    table = {
        name: _row(one) | ({"unsafe": True} if name in unsafe else {}) for name, one in operations
    }
    left_out = [[one.method, one.path] for name, one in marked if name not in table]
    parts = [
        '"""Written by `python -m skein_drivers_openapi.generate`: change the choice in\n'
        '`vendor/VERSION` or the description, not this file."""',
        "# ruff: noqa: E501, E741",
        "from typing import Any, ClassVar",
        "from skein import Driver, capability",
        f"class {choice.cls}(Driver):",
        _indent(_doc(_about(description, choice, operations))),
        f"    server: ClassVar[str] = {description.server!r}",
        f"    operations: ClassVar[dict[str, dict[str, Any]]] = {table!r}",
        *([f"    graphql_path: ClassVar[str] = {choice.graphql!r}"] if choice.graphql else []),
        *([f"    path_prefix: ClassVar[str] = {choice.prefix!r}"] if choice.prefix else []),
        *([f"    left_out: ClassVar[list[list[str]]] = {left_out!r}"] if left_out else []),
        *(_method(name, operation, name in unsafe) for name, operation in operations),
        *(_raw(name, method) for name, method in RAW.items()),
        _download(),
        *(_graphql(name) for name in GRAPHQL if choice.graphql),
    ]
    return "\n\n".join(parts) + "\n"


def _row(operation: Operation) -> dict[str, Any]:
    """What `OpenApiDriver` needs to send the operation."""
    row: dict[str, Any] = {"method": operation.method, "path": operation.path}
    params = {a.name: a.place for a in operation.arguments if a.place}
    found = {"params": params, "body": operation.media, "server": operation.server}
    return row | {key: value for key, value in found.items() if value}


def _about(description: Description, choice: Choice, operations: Named) -> str:
    tags: dict[str, list[str]] = {}
    for name, operation in operations:
        tags.setdefault(operation.tags[0] if operation.tags else "other", []).append(name)
    title = description.title or "A service"
    version = f", version {description.version}" if description.version else ""
    listed = [
        textwrap.fill(
            f"- {tag}: {', '.join(names)}",
            WIDTH,
            subsequent_indent="  ",
            break_long_words=False,
            break_on_hyphens=False,
        )
        for tag, names in tags.items()
    ]
    more = ", and GraphQL" if choice.graphql else ""
    count = f"{len(operations)} operations, by tag, and a raw call for each method{more}:"
    return f"{title}{version}.\n\n{count}\n\n" + "\n".join(listed)


def _method(name: str, operation: Operation, unsafe: bool) -> str:
    arguments = "".join(
        f", {a.name}: {a.hint}" + ("" if a.required else _optional(a.hint))
        for a in operation.arguments
    )
    about = f"{operation.summary}\n\n`{operation.method} {line(operation.path)}`"
    if unsafe:
        about += "\n\nNot safe to repeat."
    return _capability(name, "" if unsafe else flag_of(operation.method), arguments, about)


def _optional(hint: str) -> str:
    return " = None" if hint == "Any" else " | None = None"


def _raw(name: str, method: str) -> str:
    body = "" if flag_of(method) == "read_only" else ", body: Any = None"
    arguments = f", path: str, params: dict[str, Any] | None = None{body}"
    about = f"Send one `{method}` request to any path."
    return _capability(name, flag_of(method), arguments, about)


def _download() -> str:
    arguments = (
        ", path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None"
    )
    about = (
        "Save what `api_get` would read into the file `to`, and give its `path`, `size` and\n"
        "`sha256`. A relative `to` stays in the project's folder."
    )
    return _capability(DOWNLOAD, "idempotent", arguments, about)


def _graphql(name: str) -> str:
    about = {
        "graphql": "Send one GraphQL document and give the `data` of the answer. It may hold a "
        "mutation, so the call is not safe to repeat.",
        "graphql_read": "Send one GraphQL query and give the `data` of the answer. A document "
        "with a mutation is refused.",
    }[name]
    arguments = ", query: str, variables: dict[str, Any] | None = None"
    return _capability(name, GRAPHQL[name], arguments, "\n".join(textwrap.wrap(about, 88)))


def _capability(name: str, flag: str, arguments: str, about: str) -> str:
    return "\n".join(
        [
            f"    @capability({FLAGS[flag]})",
            f"    def {name}(self{arguments}) -> Any:",
            _indent(_doc(about), 8),
            "        raise NotImplementedError",
        ]
    )


def _doc(text: str) -> str:
    """A docstring. The text is not ours, so nothing in it can end the string."""
    safe = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"""{safe}\n"""' if "\n" in safe else f'"""{safe}"""'


def _indent(text: str, spaces: int = 4) -> str:
    return textwrap.indent(text, " " * spaces)


def _format(source: str) -> str:
    command = [sys.executable, "-m", "ruff", "format", "--isolated", "--line-length", "100"]
    command += ["--target-version", "py311", "--stdin-filename", "generated.py", "-"]
    done = subprocess.run(command, input=source, capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        raise DescriptionError(
            f"the code cannot be formatted; is skein-drivers-openapi[generate] installed? "
            f"{done.stderr.strip()}"
        )
    return done.stdout


def _script(choice: Choice, answers: dict[str, Any]) -> bytes:
    head = (
        f"# Written by the generator: an empty answer for every capability of {choice.cls}.\n"
        "# Real ones are in <capability>.json.\n"
    )
    body: str = yaml.safe_dump({"answers": answers}, sort_keys=False, allow_unicode=True)
    return (head + body).encode()


def _version(
    files: list[str], digests: list[str], parts: list[Description], choice: Choice
) -> bytes:
    rows = [
        row
        for file, digest, part, url in zip(files, digests, parts, choice.urls, strict=True)
        for row in (
            ("file", file),
            ("sha256", digest),
            ("title", part.title),
            ("version", part.version),
            ("url", url),
            ("fetched", choice.fetched),
        )
    ]
    rows += [
        ("driver", choice.name),
        ("class", choice.cls),
        *([("names", choice.names)] if choice.names != "id" else []),
        *([("graphql", choice.graphql)] if choice.graphql else []),
        *(("only", pattern) for pattern in choice.only),
        *(("skip", pattern) for pattern in choice.skip),
        *(("unsafe", pattern) for pattern in choice.unsafe),
        *(("header", name) for name in choice.headers),
        *(("query", name) for name in choice.queries),
        *([("prefix", choice.prefix)] if choice.prefix else []),
    ]
    return "".join(f"{key}: {value}\n" for key, value in rows).encode()


if __name__ == "__main__":
    sys.exit(main())
