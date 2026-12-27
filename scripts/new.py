"""Create a new driver package from a template.

    uv run python scripts/new.py driver <name>
    uv run python scripts/new.py driver <name> --generated <description> [--class <Name>]
        [--url <address>] [--fetched <day>] [--only <pattern>] [--skip <pattern>]

<name> is the binding name in lower case (letters, digits, underscores), for example
`slack`. It creates packages/<name>/, ready for `make check`:

- without --generated, from templates/driver: the contract <Name>, the implementation
  Local<Name>, a fixture, tests and a README;
- with --generated, from templates/generated: the contract <Name> written from the OpenAPI
  description, the driver <Name>Api, the fake Scripted<Name>, tests and a README. The other
  options go to the generator (docs/openapi.md).
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "driver"
GENERATED = ROOT / "templates" / "generated"
INSTALL = "```console\nuv add skein-drivers-{package}\n```"
TEST = "## Test it\n\n```console\nuv run pytest {} -q\n"  # in the README of the package
FLAGS = {"read_only=True": "read_only", "idempotent=True": "idempotent", "": ""}


def main(argv: list[str]) -> int:
    if len(argv) < 3 or argv[1] != "driver" or not re.fullmatch(r"[a-z][a-z0-9_]*", argv[2]):
        print(__doc__, file=sys.stderr)
        return 2
    name = argv[2]
    parser = argparse.ArgumentParser(prog="new.py driver <name>")
    parser.add_argument("--generated", type=Path)
    parser.add_argument("--class", dest="cls")
    given, more = parser.parse_known_args(argv[3:])
    if given.generated is None and len(argv) > 3:
        print(__doc__, file=sys.stderr)
        return 2
    camel = given.cls or "".join(part.capitalize() for part in name.split("_"))
    target = ROOT / "packages" / name
    if target.exists():
        print(f"{target} exists already", file=sys.stderr)
        return 1
    if given.generated is None:
        _by_hand(target, name, camel)
        step = 3
    else:
        try:
            _generated(target, name, camel, given.generated, more)
        except subprocess.CalledProcessError as error:
            shutil.rmtree(target)  # made a moment ago, by this script
            print(error.stderr or f"cannot make {target}", file=sys.stderr)
            return 1
        step = 2
    print(f"created {target.relative_to(ROOT)}; next: CONTRIBUTING.md, step {step}")
    return 0


def _by_hand(target: Path, name: str, camel: str) -> None:
    shutil.copytree(TEMPLATE, target, ignore=shutil.ignore_patterns("__pycache__"))
    _replace(
        target,
        [
            ("An example driver: the template for new drivers.", f"The {name} driver."),
            (
                "The `example` driver for Skein is the template for a new driver package.",
                f"The `{name}` driver for Skein: write here what it connects to.",
            ),
            (
                "Do not install this package. Copy it with "
                "`uv run python scripts/new.py driver <name>`.",
                INSTALL.format(package=name.replace("_", "-")),
            ),
            (TEST.format("templates/driver"), TEST.format(f"packages/{name}")),
            ("blob/main/templates/driver/", f"blob/main/packages/{name}/"),
            ("drivers.example", f"drivers.{name}"),
            ("| [example] ", f"| [{name}] "),
            ("[example] echo", f"[{name}] echo"),
            ('{"example": [', f'{{"{name}": ['),
            ("skein_drivers_example", f"skein_drivers_{name}"),
            ("skein-drivers-example", f"skein-drivers-{name.replace('_', '-')}"),
            ("LocalExample", f"Local{camel}"),
            ("Example", camel),
            ("driver-example", f"driver-{name}"),
            ("example.yaml", f"{camel.lower()}.yaml"),
            ("example_calls", f"{name}_calls"),
            ("example =", f"{name} ="),
            ("local_example", f"local_{name}"),
        ],
    )
    (target / "src" / "skein_drivers_example").rename(target / "src" / f"skein_drivers_{name}")
    # the fixture is named after the contract class in lower case (core docs/18, L023)
    (target / "fixtures" / "example.yaml").rename(target / "fixtures" / f"{camel.lower()}.yaml")
    (target / "tests" / "test_example.py").rename(target / "tests" / f"test_{name}.py")


def _generated(target: Path, name: str, camel: str, description: Path, more: list[str]) -> None:
    # What the generator writes, and the answers recorded for the template's own service.
    own = shutil.ignore_patterns("__pycache__", "vendor", "generated.py", "*.yaml", "*.json")
    shutil.copytree(GENERATED, target, ignore=own)
    _replace(
        target,
        [
            (
                "Do not install this package. Make your own with "
                "`uv run python scripts/new.py driver <name> --generated <description>`.",
                INSTALL.format(package=name.replace("_", "-")),
            ),
            (TEST.format("templates/generated"), TEST.format(f"packages/{name}")),
            ("blob/main/templates/generated/", f"blob/main/packages/{name}/"),
            ("skein-drivers-bookshop", f"skein-drivers-{name.replace('_', '-')}"),
            ("bookshop.yaml", f"{camel.lower()}.yaml"),
            ("Bookshop", camel),
            ("BOOKSHOP", name.upper()),
            ("bookshop", name),
        ],
    )
    source = target / "src" / f"skein_drivers_{name}"
    (target / "src" / "skein_drivers_bookshop").rename(source)
    (target / "tests" / "test_bookshop.py").rename(target / "tests" / f"test_{name}.py")
    command = ["skein_drivers_openapi.generate", str(description), "--package", str(target)]
    _python(*command, "--name", name, "--class", camel, *more)
    flags = re.findall(
        r"^    @capability\((.*)\)\n    def (\w+)\(", (source / "generated.py").read_text(), re.M
    )
    table = "".join(f'    "{found}": "{FLAGS[flag]}",\n' for flag, found in flags)
    path = target / "tests" / "test_flags.py"
    text = re.sub(
        r"FLAGS = \{.*?^\}", f"FLAGS = {{\n{table}}}", path.read_text(), flags=re.S | re.M
    )
    path.write_text(text, encoding="utf-8")
    # The new name changes the order of the imports and the length of some lines.
    _python("ruff", "check", "--quiet", "--select", "I", "--fix", str(target))
    _python("ruff", "format", "--quiet", "--line-length", "100", str(target))


def _python(*command: str) -> None:
    subprocess.run(
        [sys.executable, "-m", *command], cwd=Path.cwd(), check=True, capture_output=True, text=True
    )


def _replace(target: Path, replacements: list[tuple[str, str]]) -> None:
    for path in sorted(target.rglob("*")):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            for old, new in replacements:
                text = text.replace(old, new)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
