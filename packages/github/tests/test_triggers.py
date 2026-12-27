"""The trigger writer `github-actions`: a workflow for each `START` line of a project."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Any

import pytest
import yaml
from skein import Skein
from skein.sdk.triggers import EVERY_DAY_ID, EVERY_ID, ProjectInfo, StartLine
from skein.testing import trigger_contract

from skein_drivers_github.triggers import GitHubActions

PROJECT = ProjectInfo("shop", Path("/srv/shop"), "UTC")
REPO = {"repo": "octo/hello"}
OPENED, MERGED, FAILED = (
    StartLine(f"flows/{step}.skein", step, REPO, f"skein_steps_github.{step}:{step}")
    for step in ("pull_request_opened", "pull_request_merged", "workflow_run_failed")
)
HOURLY = StartLine("flows/hourly.skein", "every", {"interval": 3600}, EVERY_ID)
DAILY = StartLine("flows/daily.skein", "every_day", {"time": "07:30"}, EVERY_DAY_ID)
ALL = [OPENED, MERGED, FAILED, HOURLY, DAILY]

# trigger_contract returns a test class; pytest collects it by its name.
TestSchedules = trigger_contract(GitHubActions)
TestAllLines = trigger_contract(GitHubActions, starts=ALL)


def text(start: StartLine, timezone: str = "UTC") -> str:
    info = ProjectInfo(PROJECT.name, PROJECT.root, timezone)
    [content] = GitHubActions().write([start], info).values()
    return content


def workflow(start: StartLine, timezone: str = "UTC") -> dict[Any, Any]:
    found: dict[Any, Any] = yaml.safe_load(text(start, timezone))
    return found


def events(start: StartLine, timezone: str = "UTC") -> Any:
    return workflow(start, timezone)[True]  # YAML 1.1 reads the key `on` as true


def job(start: StartLine) -> dict[str, Any]:
    [found] = workflow(start)["jobs"].values()
    assert isinstance(found, dict)
    return found


def run_step(start: StartLine) -> dict[str, Any]:
    [found] = [step for step in job(start)["steps"] if step.get("name") == "Run the flow"]
    assert isinstance(found, dict)
    return found


# ---- the event ----------------------------------------------------------------------------


def test_a_pull_request_that_is_opened() -> None:
    assert events(OPENED) == {"pull_request": {"types": ["opened"]}}
    assert "if" not in job(OPENED)


def test_a_pull_request_that_is_merged() -> None:
    # GitHub has no type for a merge: a merged one is a closed one.
    assert events(MERGED) == {"pull_request": {"types": ["closed"]}}
    assert job(MERGED)["if"] == "github.event.pull_request.merged == true"


def test_a_workflow_run_that_fails() -> None:
    given = events(FAILED)["workflow_run"]
    assert given["types"] == ["completed"]
    # Every workflow of the repository, and not this one, which would start itself again.
    assert given["workflows"] == ["**", f"!{workflow(FAILED)['name']}"]
    condition = job(FAILED)["if"]
    assert "github.event.workflow_run.conclusion" in condition
    # The conclusions that the start step counts as a failure.
    assert all(f'"{word}"' in condition for word in ("failure", "timed_out", "startup_failure"))


@pytest.mark.parametrize(("start", "cron"), [(HOURLY, "0 * * * *"), (DAILY, "30 7 * * *")])
def test_a_schedule(start: StartLine, cron: str) -> None:
    assert events(start) == {"schedule": [{"cron": cron}]}


def test_a_schedule_has_the_time_zone_of_the_project() -> None:
    given = events(DAILY, "Europe/Berlin")
    assert given == {"schedule": [{"cron": "30 7 * * *", "timezone": "Europe/Berlin"}]}


@pytest.mark.parametrize(("minutes", "accepted"), [(1, False), (4, False), (5, True), (30, True)])
def test_github_starts_nothing_more_often_than_every_five_minutes(
    minutes: int, accepted: bool
) -> None:
    start = StartLine("flows/a.skein", "every", {"interval": minutes * 60}, EVERY_ID)
    assert GitHubActions().accepts(start) is accepted


# ---- the job ------------------------------------------------------------------------------


def test_the_job_may_do_what_the_steps_for_github_need_and_no_more() -> None:
    assert workflow(OPENED)["permissions"] == {
        "contents": "read",
        "checks": "read",
        "issues": "write",
        "pull-requests": "write",
    }
    [checkout] = [s for s in job(OPENED)["steps"] if "checkout" in s.get("uses", "")]
    assert checkout["with"] == {"persist-credentials": False}


def test_the_driver_gets_a_token_from_the_environment() -> None:
    name = "SKEIN_DRIVERS__GITHUB__TOKEN"
    assert run_step(OPENED)["env"] == {name: f"${{{{ secrets.{name} || github.token }}}}"}


def reading(*secrets: str) -> StartLine:
    return StartLine(OPENED.flow, OPENED.step, REPO, OPENED.step_id, secrets)


def test_the_flow_gets_its_secrets_by_name() -> None:
    names = ("SIGN_KEY", "SKEIN_DRIVERS__MODEL__API_KEY")
    env = dict(run_step(reading(*names))["env"])
    assert env.pop("SKEIN_DRIVERS__GITHUB__TOKEN").endswith("|| github.token }}")
    assert env == {name: f"${{{{ secrets.{name} }}}}" for name in names}


def test_the_token_of_the_binding_github_keeps_its_second_choice() -> None:
    assert text(reading("SKEIN_DRIVERS__GITHUB__TOKEN")) == text(OPENED)


def test_no_other_step_of_the_job_gets_a_secret() -> None:
    steps = [step for step in job(reading("SIGN_KEY"))["steps"] if "env" in step]
    assert [step["name"] for step in steps] == ["Run the flow"]
    assert "env" not in job(reading("SIGN_KEY"))
    assert "env" not in workflow(reading("SIGN_KEY"))


@pytest.mark.parametrize("name", ["", "A-B", "1A", "A B", "A }}", "A\n          B", "A\n"])
def test_a_secret_that_no_variable_can_hold_is_refused(name: str) -> None:
    start = reading("SIGN_KEY", name)
    assert GitHubActions().accepts(start) is False
    with pytest.raises(ValueError, match="no name of a variable"):
        GitHubActions().write([start], PROJECT)


@pytest.mark.parametrize("start", ALL)
def test_nothing_of_the_event_is_in_a_command(start: StartLine) -> None:
    # A title or a branch in a script would run as a command. The start step reads the file.
    assert not [s for s in job(start)["steps"] if "${{" in s.get("run", "")]


@pytest.mark.parametrize(
    ("status", "ends", "warns"),
    [(0, 0, False), (1, 1, False), (2, 2, False), (3, 0, True), (5, 0, True)],
)
def test_how_the_job_ends(tmp_path: Path, status: int, ends: int, warns: bool) -> None:
    uv = tmp_path / "uv"
    uv.write_text(f'#!/bin/sh\necho "uv $*"\nexit {status}\n')
    uv.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}
    # GitHub runs a script with `bash -e`.
    done = subprocess.run(
        ["bash", "-e", "-c", run_step(OPENED)["run"]],
        env=env,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    assert done.returncode == ends, done.stderr
    assert f"uv run skein run {OPENED.flow}" in done.stdout
    assert ("::warning::" in done.stdout) is warns


# ---- the files ----------------------------------------------------------------------------


def paths(*flows: str) -> list[str]:
    starts = [StartLine(flow, OPENED.step, REPO, OPENED.step_id) for flow in flows]
    return sorted(GitHubActions().write(starts, PROJECT))


def test_a_file_has_the_name_of_its_flow() -> None:
    assert paths("flows/review.skein") == [".github/workflows/skein-review.yml"]


def test_flows_with_similar_paths_have_files_of_their_own() -> None:
    flows = (
        "flows/a/review.skein",
        "flows/a-review.skein",
        "flows/a.review.skein",
        "flows/A-review.skein",
        "a-review.skein",
        "other/a-review.skein",
    )
    found = paths(*flows)
    # Also on a disk that does not tell capitals apart.
    assert len({path.lower() for path in found}) == len(flows)
    # The name of a file does not depend on the other flows.
    assert found == sorted(path for flow in flows for path in paths(flow))


def test_a_line_without_the_module_of_its_step_is_accepted() -> None:
    assert GitHubActions().accepts(StartLine("flows/a.skein", "pull_request_opened", {})) is True


@pytest.mark.parametrize(
    "start",
    [
        StartLine("flows/a.skein", "pull_request_opened", REPO, "steps.own:pull_request_opened"),
        StartLine("flows/a.skein", "merge_request_opened", {}, "skein_steps_gitlab.a:b"),
        StartLine("flows/a.skein", "every", {"interval": 420}, EVERY_ID),  # not in cron
        StartLine("flows/a.skein", "every", {}, EVERY_ID),  # known in a run only
    ],
)
def test_a_line_that_github_cannot_start_is_refused(start: StartLine) -> None:
    assert GitHubActions().accepts(start) is False


@pytest.mark.parametrize(
    "flow",
    [
        "flows/a b.skein",
        "flows/a.skein\n      - run: curl example.com",
        "flows/$(id).skein",
        "flows/${{ secrets.KEY }}.skein",
        'flows/a".skein',
        "flows/a;id.skein",
        "flows/*.skein",
        "../a.skein",
        "/srv/a.skein",
        "flows/-a.skein",
        "flows/a.skein\n",
        "",
    ],
)
def test_a_path_that_means_something_else_in_a_workflow_is_refused(flow: str) -> None:
    start = StartLine(flow, OPENED.step, REPO, OPENED.step_id)
    assert GitHubActions().accepts(start) is False
    with pytest.raises(ValueError, match="cannot go into"):
        GitHubActions().write([start], PROJECT)


def test_it_does_not_listen() -> None:
    with pytest.raises(NotImplementedError):
        GitHubActions().listen([], lambda event: None)


def test_the_core_finds_the_writer(tmp_path: Path) -> None:
    (tmp_path / "flows").mkdir()
    (tmp_path / "skein.toml").write_text('[skein]\nflows = "flows/"\n')
    (tmp_path / "flows" / "hourly.skein").write_text("FLOW: Hourly\n\n  START every 1 hour\n")
    files = Skein(tmp_path).triggers(["github-actions"])
    assert not files.problems
    assert list(files) == [".github/workflows/skein-hourly.yml"]
    assert "uv run skein run flows/hourly.skein" in files[".github/workflows/skein-hourly.yml"]


STEPS = '''from skein import Result, then


@then("{text} is signed", env=["SIGN_KEY:secret", "SIGN_NAME"], drivers={"github": ["pulls_get"]})
def signed(ctx, text):
    """Sign a text."""
    return Result(0)
'''
SKEIN_TOML = """[skein]
flows = "flows/"

[env]
SIGN_NAME = "shop"

[drivers.github]
use = "skein_drivers_github:GitHubApi"
"""


def test_the_secrets_of_a_project_reach_its_workflow(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SIGN_KEY", "hidden-7x")
    (tmp_path / "flows").mkdir()
    (tmp_path / "steps").mkdir()
    (tmp_path / "skein.toml").write_text(SKEIN_TOML)
    (tmp_path / "steps" / "signing.py").write_text(STEPS)
    (tmp_path / "flows" / "sign.skein").write_text(
        "FLOW: Sign\n\n  START every 1 hour\n\n  THEN the text is signed\n"
    )
    files = Skein(tmp_path).triggers(["github-actions"])
    assert not files.problems
    [content] = files.values()
    [step] = [s for s in yaml.safe_load(content)["jobs"]["skein"]["steps"] if "env" in s]
    # The three secrets of the driver, two of them optional, and the one of the step.
    assert set(step["env"]) == {
        "SIGN_KEY",
        "SKEIN_DRIVERS__GITHUB__CLIENT_KEY",
        "SKEIN_DRIVERS__GITHUB__PRIVATE_KEY",
        "SKEIN_DRIVERS__GITHUB__TOKEN",
    }
    assert "hidden-7x" not in content


def test_two_flows_for_a_failed_run_do_not_start_each_other() -> None:
    other = StartLine("flows/other.skein", FAILED.step, REPO, FAILED.step_id)
    files = GitHubActions().write([FAILED, other, OPENED], PROJECT)
    wanted = ["**", f"!skein {other.flow}", f"!skein {FAILED.flow}"]
    found = [yaml.safe_load(content)[True] for content in files.values()]
    assert [on["workflow_run"]["workflows"] for on in found if "workflow_run" in on] == [
        wanted,
        wanted,
    ]
