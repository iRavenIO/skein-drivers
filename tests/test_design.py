"""The logo files are those of the design, and no page or file brings a look of its own.

What a file may hold is in docs/design-use.md of the workspace: no colour, no picture but the
logo, no font, and diagrams in Mermaid with the fixed class lines."""

from __future__ import annotations

import hashlib
import os
import re
from collections.abc import Iterator
from pathlib import Path

import pytest
from readme import logo

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "docs" / "logo"
# These two are there when the workspace is beside us.
DESIGN = ROOT.parent / "design" / "iraven" / "logo"
USE = ROOT.parent / "docs" / "design-use.md"
SHA256 = {
    "skein-ink.svg": "6302ff295dc537a161a6198c22f0027fcbbaf45666ce5cbd3a788e5410e3f644",
    "skein-white.svg": "9738800e6fee06120d1aadff1bdc89f7635964e6c5f6879139b79d5260f8e41e",
}

# `vendor` holds the files of others, `tasks` the record of the work.
SKIPPED = {"vendor", "tasks", "dist", "logs", "__pycache__", "node_modules"}
PICTURES = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".bmp", ".pdf"}
FONTS = {".woff", ".woff2", ".ttf", ".otf", ".eot"}

HEX = r"(?<![\w/&.)-])#(?:[0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|(?=[0-9]*[A-Fa-f])[0-9A-Fa-f]{3,4})\b"
COLOUR = re.compile(rf"{HEX}|\b(?:rgb|hsl)a?\(\s*\d")
IMAGE = re.compile(r"!\[[^\]]*\]\(|!\[[^\]]*\]\[|<img\b|<svg\b", re.I)
DIAGRAM = re.compile(r"^ *```mermaid\n(.*?)^ *```", re.S | re.M)
CLASSES = """\
classDef main fill:#FF8A5C,stroke:#C4481A,color:#0C2029,stroke-width:2px
classDef part stroke:#137D75,stroke-width:2px""".splitlines()
NAMES = {line.split()[1] for line in CLASSES}


def files() -> Iterator[Path]:
    """Every file of the repository but those of others."""
    for folder, below, names in os.walk(ROOT):
        below[:] = [
            name
            for name in below
            if name not in SKIPPED and (not name.startswith(".") or name == ".github")
        ]
        yield from (Path(folder, name) for name in names)


def diagram_faults(diagram: str) -> list[str]:
    """What a Mermaid diagram says about its look beyond the class lines."""
    lines = [line.strip() for line in diagram.splitlines()]
    look = r"%%\{|(?:classDef|style|linkStyle)\b"
    faults = [line for line in lines if re.match(look, line) and line not in CLASSES]
    rest = [line for line in lines if not line.startswith("classDef ")]
    faults += [line for line in rest if COLOUR.search(line) and line not in faults]
    used = re.findall(r":::(\w+)", diagram)
    for line in rest:
        if found := re.match(r"class\s+(\S+)\s+(\w+)", line):
            used += [found[2]] * len(found[1].split(","))
    faults += [f"the class {name}" for name in used if name not in NAMES]
    defined = {line.split()[1] for line in lines if line in CLASSES}
    faults += [f"{name} has no class line" for name in sorted({*used} & NAMES - defined)]
    if used.count("main") > 1:
        faults.append("more than one main")
    return faults


def page_faults(text: str, up: str = "") -> list[str]:
    """What a page may not hold: a picture but the logo, a colour, a look of a diagram."""
    faults = [fault for found in DIAGRAM.findall(text) for fault in diagram_faults(found)]
    rest = DIAGRAM.sub("", text)
    if rest.startswith(logo(up)):
        rest = rest.removeprefix(logo(up))
    return faults + [
        line for line in rest.splitlines() if IMAGE.search(line) or COLOUR.search(line)
    ]


@pytest.mark.parametrize("name", SHA256)
def test_a_logo_file_is_the_one_of_the_design(name: str) -> None:
    ours = (LOGO / name).read_bytes()
    assert hashlib.sha256(ours).hexdigest() == SHA256[name]
    if DESIGN.is_dir():
        assert ours == (DESIGN / name).read_bytes()


@pytest.mark.skipif(not USE.is_file(), reason="the workspace is not beside this repository")
def test_the_class_lines_are_those_of_the_design() -> None:
    lines = [line for line in USE.read_text(encoding="utf-8").splitlines() if "classDef " in line]
    assert lines == CLASSES


def test_the_folder_holds_nothing_else() -> None:
    assert {path.name for path in LOGO.iterdir()} == {*SHA256, "README.md"}


def test_there_is_no_other_picture_and_no_font() -> None:
    found = [
        path.relative_to(ROOT)
        for path in files()
        if path.suffix.lower() in PICTURES | FONTS and path.parent != LOGO
    ]
    # A picture that a test gives to a model is data, not a view.
    assert [path for path in found if "tests" not in path.parts] == []


def test_no_file_holds_a_colour_and_no_page_another_picture() -> None:
    faults: dict[str, list[str]] = {}
    for path in files():
        if path == Path(__file__) or path.parent == LOGO:
            continue
        data = path.read_bytes()
        if b"\0" in data:
            continue
        text = data.decode("utf-8", errors="replace")
        if path.suffix == ".md":
            found = page_faults(text, "../" * (len(path.relative_to(ROOT).parts) - 1))
        else:
            found = [line for line in text.splitlines() if COLOUR.search(line)]
        if found:
            faults[str(path.relative_to(ROOT))] = found
    assert faults == {}


def test_only_the_core_knows_the_terminal() -> None:
    """What a person sees goes through `skein.look`. It alone writes an escape code and asks
    whether an output is a terminal."""
    own = re.compile(r"\\x1b|\\033|\\u001b|\\e\[|\x1b|\bisatty\b|\bget_terminal_size\b", re.I)
    code = [path for path in files() if path.suffix == ".py" and "tests" not in path.parts]
    assert len(code) > 100
    found = [path.relative_to(ROOT) for path in code if own.search(path.read_text("utf-8"))]
    assert found == []


GOOD = "\n".join(["flowchart LR", "  a[Step]:::main --> b[Driver]", "  class b part", *CLASSES])


@pytest.mark.parametrize(
    ("text", "faults"),
    [
        (logo("") + "\n# Skein\n", 0),
        (logo("../../"), 1),  # the paths of another folder
        ("\n" + logo(""), 1),  # not at the top
        ("[![build](https://example.com/badge.svg)](https://example.com)", 1),
        ("![a flow](flow.png)", 1),
        ('<img src="flow.png">', 1),
        ("The accent is #FF8A5C.", 1),
        ("`#fa0` and `rgb(1, 2, 3)`", 1),
        ("See #123 and [how](docs/email.md#add).", 0),
        (f"```mermaid\n{GOOD}\n```\n", 0),
        (f"```mermaid\n%%{{init: {{'theme': 'dark'}}}}%%\n{GOOD}\n```\n", 1),
        (f"```mermaid\n{GOOD}\nstyle b fill:#fff\n```\n", 1),
        (f"```mermaid\n{GOOD}\nclassDef other stroke:red\n```\n", 1),
        (f"```mermaid\n{GOOD}\nc:::other\n```\n", 1),
        (f"```mermaid\n{GOOD}\nc:::main\n```\n", 1),
        ("```mermaid\nflowchart LR\n  a:::part\n```\n", 1),
        # A kind and a state are said in words: they have no class.
        *(
            (f"```mermaid\n{GOOD}\nc:::{name}\n```\n", 1)
            for name in ("input", "model", "tools", "files", "good", "bad")
        ),
        (f"```mermaid\n{GOOD}\nclassDef files stroke:#137D75,stroke-width:2px\n```\n", 1),
    ],
)
def test_the_check_sees_a_fault(text: str, faults: int) -> None:
    assert len(page_faults(text)) == faults
