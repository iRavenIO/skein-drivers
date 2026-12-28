"""`scripts/new.py driver <name> --generated <description>` makes a package that lints and passes
its own tests, and its fake works as a binding of a flow."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from readme import heading_fault, read, same
from readme import run as show
from skein.testing import run_flow

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "generated"
SHELF = ROOT / "packages" / "openapi" / "tests" / "descriptions" / "shelf.yaml"


def run(*command: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    folder = tmp_path / "Drivers"
    for name in ("scripts", "templates"):
        shutil.copytree(ROOT / name, folder / name, ignore=shutil.ignore_patterns("__pycache__"))
    (folder / "packages").mkdir()
    return folder


@pytest.mark.parametrize(
    ("name", "more", "cls"), [("shelf", [], "Shelf"), ("an_api", ["--class", "AnAPI"], "AnAPI")]
)
def test_a_generated_driver_lints_and_passes_its_tests(
    repository: Path, name: str, more: list[str], cls: str
) -> None:
    made = run(
        sys.executable,
        *("scripts/new.py", "driver", name, "--generated", str(SHELF)),
        *("--url", "https://shelf.example/openapi.yaml", "--fetched", "2026-12-23", *more),
        cwd=repository,
    )
    assert made.returncode == 0, made.stderr
    package = repository / "packages" / name
    source = package / "src" / f"skein_drivers_{name}"
    assert f"class {cls}(Driver)" in (source / "generated.py").read_text()
    # The contract has `api_download`, which the runtime got with 0.8.0.
    assert "skein-drivers-openapi>=0.9.0" in (package / "pyproject.toml").read_text()
    assert "url: https://shelf.example" in (package / "vendor" / "VERSION").read_text()
    assert '"add_book": "",' in (package / "tests" / "test_flags.py").read_text()
    for path in package.rglob("*"):  # nothing of the template is left
        assert "bookshop" not in path.name.lower()
        if path.is_file():
            assert "bookshop" not in path.read_text(encoding="utf-8").lower(), path
    # The README of the copy begins with a flow that runs and gives the output on the page.
    text = (package / "README.md").read_text(encoding="utf-8")
    assert heading_fault(text) is None
    assert "uv add " in text and f"pytest packages/{name} -q" in text
    assert "Do not install" not in text and "templates/" not in text
    page = read(text)
    assert page.name == f"skein-drivers-{name.replace('_', '-')}"
    assert same(output := show(page, package), page.output), output
    bin_folder = Path(sys.executable).parent
    ruff = str(bin_folder / "ruff")
    checks = (
        [str(bin_folder / "skein"), "lint", str(package)],
        [ruff, "format", "--check", "--line-length", "100", str(package)],
        [ruff, "check", "--line-length", "100", "--select", "E,F,UP,B,SIM", str(package)],
        # the package is not installed: its sources go on the import path of its own tests
        [
            *(sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"),
            *("--rootdir", str(package), "-o", f"pythonpath={package / 'src'}"),
            str(package / "tests"),
        ],
    )
    # Which import is our own depends on the folder ruff runs in: the root, as in `make check`.
    done = run(ruff, "check", "--select", "I", str(package), cwd=repository)
    assert done.returncode == 0, done.stdout
    for command in checks:
        done = run(*command, cwd=package)
        assert done.returncode == 0, done.stdout + done.stderr


def test_a_description_that_cannot_be_used_leaves_no_package(repository: Path) -> None:
    (repository / "bad.json").write_text('{"swagger": "1.2"}')
    command = ("scripts/new.py", "driver", "bad", "--generated", "bad.json")
    made = run(sys.executable, *command, cwd=repository)
    assert made.returncode == 1
    assert "OpenAPI 3.0, 3.1 or 3.2" in made.stderr
    assert not (repository / "packages" / "bad").exists()


def test_the_options_of_the_generator_need_a_description(repository: Path) -> None:
    made = run(sys.executable, "scripts/new.py", "driver", "x", "--only", "a", cwd=repository)
    assert made.returncode == 2
    assert not (repository / "packages" / "x").exists()


def test_the_fake_of_a_generated_driver_as_a_binding(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The worked example of docs/openapi.md.
    monkeypatch.setenv("PYTHONPATH", str(TEMPLATE / "src"))
    (tmp_path / "steps").mkdir()
    (tmp_path / "flows").mkdir()
    (tmp_path / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.bookshop]\nuse = "skein_drivers_bookshop:ScriptedBookshop"\n'
    )
    (tmp_path / "steps" / "books.py").write_text(
        "from skein import Result, given\n\n\n"
        "@given(\n"
        '    "the books about {subject}",\n'
        '    drivers={"bookshop": ["list_books"]},\n'
        '    outputs={"titles": list},\n'
        ")\n"
        "def books_about(ctx, subject):\n"
        '    """The titles of the books about a subject."""\n'
        "    found = ctx.drivers.bookshop.list_books(subject=subject)\n"
        '    return Result(0, outputs={"titles": [book["title"] for book in found]})\n'
    )
    flow = tmp_path / "flows" / "books.skein"
    flow.write_text(
        "FLOW: Books\n\n  SCENARIO: Main\n    GIVEN the books about {input.subject}\n"
        "      AS [found]\n"
    )
    result = run_flow(flow, {"subject": "sea"}, root=tmp_path)
    assert result.status == "passed", result.explain()
    assert result.outputs("found") == {"titles": ["Moby-Dick", "The Sea, the Sea"]}
