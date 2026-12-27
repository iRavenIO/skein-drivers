"""A README begins with the logo, one sentence, the smallest flow that runs, and its output.
Each flow runs here, and prints what its page says. All packages have the same headings."""

from __future__ import annotations

from pathlib import Path

import pytest
from readme import FILES, absolute_path, heading_fault, logo, read, run, same

ROOT = Path(__file__).resolve().parent.parent
# Every README that shows what a package does. The one of a folder is an index and has no logo.
READMES = [
    ".",
    *(
        str(path.parent.relative_to(ROOT))
        for folder in ("packages", "templates")
        for path in sorted((ROOT / folder).glob("*/pyproject.toml"))
    ),
]
# A library without a flow of its own: the smallest description, and what the generator says.
NO_FLOW = {"packages/openapi"}


@pytest.mark.parametrize("folder", READMES)
def test_the_readme_begins_with_a_flow_that_gives_this_output(folder: str) -> None:
    path = ROOT / folder / "README.md"
    up = "../" * (len(path.relative_to(ROOT).parts) - 1)
    readme = read(path.read_text(encoding="utf-8"), up)
    assert readme.kind == ("yaml" if folder in NO_FLOW else "skein")
    output = run(readme, path.parent)
    assert same(output, readme.output), output


@pytest.mark.parametrize("folder", READMES[1:])
def test_every_package_has_the_same_headings_in_one_order(folder: str) -> None:
    text = (ROOT / folder / "README.md").read_text(encoding="utf-8")
    if folder in NO_FLOW:
        text = text.replace("## What it wrote\n", f"{FILES}\n", 1)
    assert heading_fault(text) is None


HEADINGS = "\n".join(
    f"## {name}\n\nWords.\n"
    for name in (
        "The files of this flow",
        "Install",
        "Settings",
        "Large files",
        "What is here",
        "A new description",
        "Test it",
        "Not finished",
        "Documents",
    )
)


@pytest.mark.parametrize(
    ("old", "new", "fault"),
    [
        ("", "", None),
        ("Words.", "```yaml\n## Install\n```", None),  # a comment in a file is no heading
        ("## Install\n", "", "Install"),
        ("## Not finished\n", "## Limits\n", "Not finished"),
        ("## Install\n", "## Large files\n\n## Install\n", "Large files"),  # before Settings
        ("## Documents\n", "## Documents\n\n## Notes\n", "Notes"),  # after Test it
        ("## What is here\n", "## What is here\n\n## Install\n", "Install"),  # twice
    ],
)
def test_a_heading_out_of_place_is_seen(old: str, new: str, fault: str | None) -> None:
    found = heading_fault(HEADINGS.replace(old, new, 1))
    assert found is None if fault is None else found is not None and fault in found


GOOD = f"""{logo("")}
# hello

It says hello.

```skein
FLOW: Hello
```

```text
$ skein run flows/hello.skein
flows/hello.skein  1 scenario, 1 line

ok       line 3  say hello  Main                                  0.4 s
         took 0.4 s

passed   1 line in 0.5 s
         see it with: skein show 20261224-143336-d869
```

## The files of this flow

`skein.toml` names the steps:

```toml
[use]
```

## Install
"""


def test_the_parts_of_a_readme() -> None:
    readme = read(GOOD, "")
    assert (readme.name, readme.kind) == ("hello", "skein")
    assert readme.files == {"flows/hello.skein": "FLOW: Hello\n", "skein.toml": "[use]\n"}
    assert same(readme.output, readme.output.replace("143336-d869", "150000-0a1b"))
    # How long a line and the run took is another number each time, and may be wider.
    assert same(readme.output, readme.output.replace("      0.4 s", "     12.0 s"))
    assert same(readme.output, readme.output.replace("in 0.5 s", "in 12.0 s"))
    # From 10 s on there is no decimal, and from a minute on there are minutes.
    assert same(readme.output, readme.output.replace("      0.4 s", "       13 s"))
    assert same(readme.output, readme.output.replace("in 0.5 s", "in 1 min 5 s"))
    # A time that a step says is part of its text.
    assert not same(readme.output, readme.output.replace("took 0.4 s", "took 0.5 s"))
    assert not same(readme.output, readme.output.replace("passed", "failed"))
    assert not same(readme.output, readme.output.replace("ok       line", "failed   line"))
    assert not same(readme.output, readme.output.replace(" in 0.5 s", ""))


@pytest.mark.parametrize(
    ("old", "new", "fault"),
    [
        ("<picture>", "# hello\n<picture>", "logo"),
        (logo(""), logo("../"), "logo"),
        ("It says hello.", "It says hello. It is small.", "one sentence"),
        ("It says hello.", "It says hello.\n\n## Install", "after the logo"),
        ("```text", "Its output:\n\n```text", "after the logo"),
        ("```text\n$ skein", "```text\nskein", "after the logo"),
        ("flows/hello.skein", "hello", "does not name the file"),
        ("`skein.toml` names the steps:\n\n", "", "no line with its path"),
    ],
)
def test_a_readme_out_of_order_is_refused(old: str, new: str, fault: str) -> None:
    with pytest.raises(ValueError, match=fault):
        read(GOOD.replace(old, new, 1), "")


@pytest.mark.parametrize(
    ("shown", "refused"),
    [
        ("         /home/ada/project/\n         data/help/a.md\n", True),
        ("         saved /private/var/folders/z4/T/tmp1/a.md\n", True),
        ("folder: /tmp/hello/.runs\n", True),
        ("         data/help/a.md and ../tmp/a.md\n", False),
        ("         https://example.com/home/a\n", False),
    ],
)
def test_an_output_with_an_absolute_path_is_refused(shown: str, refused: bool) -> None:
    assert bool(absolute_path(shown)) is refused
