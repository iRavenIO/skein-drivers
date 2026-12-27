"""`scripts/new.py driver <name>` makes a package that lints and passes its own tests (T1.2)."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from readme import heading_fault, read, same
from readme import run as show

ROOT = Path(__file__).resolve().parent.parent


def run(*command: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)


def test_a_new_driver_lints_and_passes_its_tests(tmp_path: Path) -> None:
    repository = tmp_path / "Drivers"
    for name in ("scripts", "templates"):
        shutil.copytree(
            ROOT / name, repository / name, ignore=shutil.ignore_patterns("__pycache__")
        )
    (repository / "packages").mkdir()
    made = run(sys.executable, "scripts/new.py", "driver", "slack_bot", cwd=repository)
    assert made.returncode == 0, made.stderr
    package = repository / "packages" / "slack_bot"
    assert (package / "src" / "skein_drivers_slack_bot" / "contract.py").is_file()
    assert (package / "fixtures" / "slackbot.yaml").is_file()
    skein = Path(sys.executable).parent / "skein"
    linted = run(str(skein), "lint", str(package), cwd=repository)
    assert linted.returncode == 0, linted.stdout + linted.stderr
    # The README of the copy begins with a flow that runs and gives the output on the page.
    text = (package / "README.md").read_text(encoding="utf-8")
    assert heading_fault(text) is None
    assert "uv add " in text and "pytest packages/slack_bot -q" in text
    assert "Do not install" not in text and "templates/" not in text
    page = read(text, "../../")
    assert page.name == "skein-drivers-slack-bot"
    assert same(output := show(page, package), page.output), output
    # the package is not installed: its sources go on the import path of its own tests
    tested = run(
        sys.executable,
        "-m",
        "pytest",
        "-q",
        "-p",
        "no:cacheprovider",
        "--rootdir",
        str(package),
        "-o",
        f"pythonpath={package / 'src'}",
        str(package / "tests"),
        cwd=package,
    )
    assert tested.returncode == 0, tested.stdout + tested.stderr


def test_a_bad_name_or_an_existing_package_is_refused(tmp_path: Path) -> None:
    script = ROOT / "scripts" / "new.py"
    assert run(sys.executable, str(script), "driver", "Bad-Name", cwd=tmp_path).returncode == 2
    assert run(sys.executable, str(script), "driver", "files", cwd=tmp_path).returncode == 1


def test_the_next_workflow_is_valid_yaml_and_runs_make_check() -> None:
    import yaml

    workflow = yaml.safe_load((ROOT / ".github" / "ci.next.yml").read_text())
    steps = workflow["jobs"]["check"]["steps"]
    assert any(step.get("run") == "make check" for step in steps)
