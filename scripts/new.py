"""Create a new driver package from templates/driver.

    uv run python scripts/new.py driver <name>

<name> is the binding name in lower case (letters, digits, underscores), for example
`slack`. It creates packages/<name>/ with the contract <Name>, the implementation
Local<Name>, a fixture, tests and a README, ready for `make check`.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "driver"


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[1] != "driver" or not re.fullmatch(r"[a-z][a-z0-9_]*", argv[2]):
        print(__doc__, file=sys.stderr)
        return 2
    name = argv[2]
    camel = "".join(part.capitalize() for part in name.split("_"))
    target = ROOT / "packages" / name
    if target.exists():
        print(f"{target} exists already", file=sys.stderr)
        return 1
    shutil.copytree(TEMPLATE, target, ignore=shutil.ignore_patterns("__pycache__"))
    replacements = [
        ("An example driver: the template for new drivers.", f"The {name} driver."),
        (
            "The template for a new driver package. Copy it with `scripts/new.py driver <name>`; "
            "do not install it.",
            f"The {name} driver for Skein. Describe what it connects to here.",
        ),
        ("skein_drivers_example", f"skein_drivers_{name}"),
        ("skein-drivers-example", f"skein-drivers-{name.replace('_', '-')}"),
        ("LocalExample", f"Local{camel}"),
        ("Example", camel),
        ("driver-example", f"driver-{name}"),
        ("example.yaml", f"{camel.lower()}.yaml"),
        ("example_calls", f"{name}_calls"),
        ("example =", f"{name} ="),
        ("local_example", f"local_{name}"),
    ]
    for path in sorted(target.rglob("*")):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            for old, new in replacements:
                text = text.replace(old, new)
            path.write_text(text, encoding="utf-8")
    (target / "src" / "skein_drivers_example").rename(target / "src" / f"skein_drivers_{name}")
    # the fixture is named after the contract class in lower case (core docs/18, L023)
    (target / "fixtures" / "example.yaml").rename(target / "fixtures" / f"{camel.lower()}.yaml")
    (target / "tests" / "test_example.py").rename(target / "tests" / f"test_{name}.py")
    print(f"created {target.relative_to(ROOT)}; next: CONTRIBUTING.md, step 3")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
