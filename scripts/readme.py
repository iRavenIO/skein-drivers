"""Run the flow at the top of a README, and write its output into the page.

    uv run python scripts/readme.py <folder>...

<folder> holds the README: `packages/files`, or `.` for the one of the repository. A README
begins with the logo, one sentence, the smallest flow that runs, and its output. The flow and
the files that the page shows for it go into an empty folder, and the command of the output
runs there. No service is asked: a flow that needs one names a fake in its command.

`tests/test_readmes.py` does the same and compares."""

from __future__ import annotations

import fcntl
import os
import re
import select
import shlex
import struct
import subprocess
import sys
import tempfile
import termios
import time
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = "/home/ada/project"  # stands for the folder of the run, which is another one each time
COLUMNS = 80  # of the terminal that the commands run in
FILES = "## The files of this flow"
LOGO_URL = "https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo"
# The headings of every package, in this order. HERE stands between the two groups.
BEFORE = ("The files of this flow", "Install", "Settings")
HERE = "What is here"
AFTER = ("Test it", "Not finished", "Documents")
RUN_ID = re.compile(r"\b\d{8}-\d{6}-[0-9a-f]{4}\b")
TIME = re.compile(  # how long a line or the run took, in the rows that start with a state
    r"^((?:ok|passed|failed|waiting|paused|warning|skipped)\b.*?) +(?:\d+ min )?\d+(?:\.\d)? s$",
    re.M,
)
BLOCK = re.compile(r"^```\w*\n(.*?)^```$", re.S | re.M)
NAMED = re.compile(r"^`([^`\n]+)`[^\n]*:\n\n```\w*\n(.*?)^```$", re.S | re.M)
START = re.compile(
    r"\n# (?P<name>[^\n]+)\n\n(?P<sentence>[^\n]+)\n\n"
    r"```(?P<kind>\w+)\n(?P<first>.*?)^```\n\n"
    r"```text\n\$ (?P<command>[^\n]+)\n(?P<output>.*?)^```\n",
    re.S | re.M,
)


def logo() -> str:
    """The one picture a page may have. Its addresses are full, for PyPI."""
    return (
        "<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="{LOGO_URL}/skein-white.svg">\n'
        f'  <img src="{LOGO_URL}/skein-ink.svg" alt="Skein" width="168">\n'
        "</picture>\n"
    )


@dataclass(frozen=True)
class Readme:
    name: str
    kind: str  # the language of the first block: skein, or yaml where there is no flow
    command: str
    output: str
    files: dict[str, str]  # path -> content, the flow too


def read(text: str) -> Readme:
    """The parts of a README. A ValueError says which rule of the order it breaks."""
    if not text.startswith(logo()):
        raise ValueError("it does not begin with the logo")
    found = START.match(text, len(logo()))
    if found is None:
        raise ValueError("after the logo: a title, one sentence, a flow, and its output as text")
    if not found["sentence"].endswith(".") or re.search(r"[.!?] +[A-Z`\[*]", found["sentence"]):
        raise ValueError("one sentence says what it is")
    words = shlex.split(found["command"])
    first = next((word for word in words if word.endswith((".skein", ".yaml"))), None)
    if first is None:
        raise ValueError("the command does not name the file of the first block")
    _, _, section = text.partition(f"\n{FILES}\n")
    section = section.partition("\n## ")[0]
    files = dict(NAMED.findall(section))
    if len(files) != len(BLOCK.findall(section)):
        raise ValueError(f"a file in {FILES!r} has no line with its path above it")
    files[first] = found["first"]
    return Readme(found["name"], found["kind"], found["command"], found["output"], files)


def heading_fault(text: str) -> str | None:
    """The first heading of a package's README that is missing or out of place. What only this
    package has stands between `Settings` and `Test it`."""
    found = re.findall(r"^## (.+)$", BLOCK.sub("", text), re.M)
    own = found[len(BEFORE) : len(found) - len(AFTER)]
    for name, there in zip(BEFORE, found, strict=False):
        if name != there:
            return f"{there!r} stands where {name!r} belongs"
    for name, there in zip(reversed(AFTER), reversed(found), strict=False):
        if name != there:
            return f"{there!r} stands where {name!r} belongs"
    if own.count(HERE) != 1:
        return f"{HERE!r} is there {own.count(HERE)} times"
    double = [name for name in own if name in BEFORE + AFTER]
    return f"{double[0]!r} is there twice" if double else None


# A row of a line that runs, with what stands under it. A terminal that can move its cursor writes
# the result over it; a dumb one, which this is, leaves it there.
RUNNING = re.compile(r"^running .*\n(?: .*\n)*", re.M)


def screen(written: str) -> str:
    """What stands in the terminal at the end."""
    return RUNNING.sub("", written.replace("\r\n", "\n"))


# A path from the root. It differs between computers, and where a terminal wraps it, so no name
# can stand for it in an output.
ABSOLUTE = re.compile(r"(?<![\w.:/-])/(?:home|Users|private|var|tmp|opt|root)/")


def absolute_path(output: str) -> str | None:
    """The first line of an output that names a path from the root."""
    return next((line for line in output.splitlines() if ABSOLUTE.search(line)), None)


def terminal(command: list[str], cwd: Path, env: dict[str, str]) -> tuple[int, str]:
    """What a person sees: the command in a terminal of `COLUMNS` columns, without colours."""
    master, slave = os.openpty()
    fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 24, COLUMNS, 0, 0))
    # A CI, `uv run` or the caller's own width would change what is shown.
    hidden = (
        "CI",
        "GITHUB_ACTIONS",
        "GITLAB_CI",
        "UV_RUN_RECURSION_DEPTH",
        "COLUMNS",
        "FORCE_COLOR",
    )
    env = {name: value for name, value in env.items() if name not in hidden}
    env |= {"NO_COLOR": "1", "TERM": "dumb", "PYTHONIOENCODING": "utf-8"}
    shown = bytearray()
    end = time.monotonic() + 300
    with subprocess.Popen(
        command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=slave, stderr=slave
    ) as process:
        os.close(slave)
        try:
            while True:
                if not select.select([master], [], [], max(0.0, end - time.monotonic()))[0]:
                    process.kill()
                    raise ValueError(f"no end after 300 s: {shlex.join(command)}")
                try:
                    block = os.read(master, 65536)
                except OSError:  # Linux says so when the last writer has gone
                    break
                if not block:
                    break
                shown += block
        finally:
            os.close(master)
    return process.returncode, screen(shown.decode("utf-8"))


def run(readme: Readme, package: Path) -> str:
    """The output of the command, in a folder that holds only the files of the page.

    `package` is the folder of the README. A template is not installed: its code is in `src`."""
    programs = {"skein": [str(Path(sys.executable).parent / "skein")], "python": [sys.executable]}
    program, *arguments = shlex.split(readme.command)
    environment = {key: value for key, value in os.environ.items() if not key.startswith("SKEIN_")}
    with tempfile.TemporaryDirectory() as made:
        folder = Path(made).resolve()
        for name, content in readme.files.items():
            path = folder / name
            if not path.resolve().is_relative_to(folder):
                raise ValueError(f"{name} is not in the folder of the flow")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        code, output = terminal(
            [*programs[program], *arguments],
            folder,
            {**environment, "PYTHONPATH": str(package.resolve() / "src")},
        )
        output = output.replace(str(folder), HOME)
    if code != 0:
        raise ValueError(f"$ {readme.command}\n{output}exit status {code}")
    if line := absolute_path(output):
        raise ValueError(f"$ {readme.command}\n{output}an absolute path in the output: {line}")
    return output


def same(one: str, other: str) -> bool:
    """Whether two outputs differ only in the id of the run and in the time of each line."""
    one, other = (TIME.sub(r"\1 TIME", RUN_ID.sub("RUN", text)) for text in (one, other))
    return one == other


def main(folders: list[str]) -> int:
    if not folders:
        print(__doc__, file=sys.stderr)
        return 2
    for folder in folders:
        path = (ROOT / folder / "README.md").resolve()
        text = path.read_text(encoding="utf-8")
        try:
            readme = read(text)
            output = run(readme, path.parent)
        except ValueError as error:
            print(f"{path.relative_to(ROOT)}: {error}", file=sys.stderr)
            return 1
        if same(output, readme.output):
            print(f"{path.relative_to(ROOT)}: the output is up to date")
            continue
        before = f"```text\n$ {readme.command}\n"
        text = text.replace(f"{before}{readme.output}```\n", f"{before}{output}```\n", 1)
        path.write_text(text, encoding="utf-8")
        print(f"{path.relative_to(ROOT)}: the output is new")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
