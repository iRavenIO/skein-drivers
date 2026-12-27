"""The trigger writer `gitlab-ci`: the file for GitLab CI from the `START` lines of a project."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pytest
import yaml
from skein import Skein
from skein.sdk.triggers import EVERY_DAY_ID, EVERY_ID, ProjectInfo, StartLine
from skein.testing import trigger_contract

from skein_drivers_gitlab.triggers import GitLabCI

PATH = ".gitlab/skein.gitlab-ci.yml"
PROJECT = ProjectInfo("shop", Path("/srv/shop"), "Europe/Berlin")
SHOP = {"project": "my-group/my-project"}
OPENED, MERGED, FAILED = (
    StartLine(f"flows/{step}.skein", step, SHOP, f"skein_steps_gitlab.{step}:{step}")
    for step in ("merge_request_opened", "merge_request_merged", "pipeline_failed")
)
HOURLY = StartLine("flows/hourly.skein", "every", {"interval": 3600}, EVERY_ID)
DAILY = StartLine("flows/daily.skein", "every_day", {"time": "07:30"}, EVERY_DAY_ID)
ALL = [OPENED, MERGED, FAILED, HOURLY, DAILY]

# trigger_contract returns a test class; pytest collects it by its name.
TestSchedules = trigger_contract(GitLabCI)
TestAllLines = trigger_contract(GitLabCI, starts=ALL)


def text(*starts: StartLine) -> str:
    files = GitLabCI().write(starts, PROJECT)
    assert list(files) == [PATH]
    return files[PATH]


def job(start: StartLine) -> dict[str, Any]:
    found: dict[str, Any] = yaml.safe_load(text(start))[f"skein {start.flow}"]
    return found


def rule(start: StartLine) -> str:
    [only] = job(start)["rules"]
    assert list(only) == ["if"]
    return str(only["if"])


def test_every_flow_has_a_job_that_runs_it() -> None:
    data = yaml.safe_load(text(*ALL))
    assert set(data) == {".skein-flow", *(f"skein {start.flow}" for start in ALL)}
    for start in ALL:
        own = data[f"skein {start.flow}"]
        assert own["extends"] == ".skein-flow"
        assert own["script"] == [f"uv run skein run {start.flow}"]


def test_what_the_jobs_share_is_in_one_place_that_a_project_can_change() -> None:
    shared = yaml.safe_load(text(OPENED))[".skein-flow"]
    assert shared["stage"] == "test"
    assert shared["before_script"] == ["uv sync"]
    # Paused, and passed with problems: a warning, as the exit statuses of the core say.
    assert shared["allow_failure"] == {"exit_codes": [3, 5]}
    assert not {"stage", "image", "before_script"} & set(job(OPENED))


def test_a_merge_request_that_is_opened() -> None:
    assert rule(OPENED) == '$CI_PIPELINE_SOURCE == "merge_request_event"'


def test_a_merge_request_that_is_merged() -> None:
    source, branch, message = rule(MERGED).split(" && ")
    assert (source, branch) == ('$CI_PIPELINE_SOURCE == "push"', "$CI_COMMIT_BRANCH")
    variable, pattern = message.split(" =~ ")
    assert variable == "$CI_COMMIT_MESSAGE"
    found = re.compile(pattern.strip("/"))
    # The message that GitLab writes, which the start step reads.
    merge = "Merge branch 'fix-1' into 'main'\n\nFix it\n\nSee merge request my-group/my-project!12"
    assert found.search(merge)
    assert not found.search("Fix it")


def test_a_pipeline_that_fails() -> None:
    found = job(FAILED)
    # `.post` alone starts no pipeline, and it comes after every other stage.
    assert found["stage"] == ".post"
    assert found["rules"] == [{"when": "on_failure"}]
    # GitLab CI has no variable for it. The start step reads this one.
    assert found["variables"] == {"SKEIN_PIPELINE_STATUS": "failed"}


@pytest.mark.parametrize("start", [OPENED, MERGED, HOURLY])
def test_no_other_job_says_that_the_pipeline_failed(start: StartLine) -> None:
    assert "SKEIN_PIPELINE_STATUS" not in text(start)


@pytest.mark.parametrize(("start", "cron"), [(HOURLY, "0 * * * *"), (DAILY, "30 7 * * *")])
def test_a_schedule_says_what_a_person_enters_in_gitlab(start: StartLine, cron: str) -> None:
    assert rule(start) == f'$CI_PIPELINE_SOURCE == "schedule" && $SKEIN_FLOW == "{start.flow}"'
    comments = [line for line in text(start).splitlines() if line.startswith("#")]
    [schedule] = [line for line in comments if cron in line]
    assert "Europe/Berlin" in schedule
    assert any(f"SKEIN_FLOW = {start.flow}" in line for line in comments)


def reading(*secrets: str) -> StartLine:
    return StartLine(OPENED.flow, OPENED.step, SHOP, OPENED.step_id, secrets)


def test_the_file_names_the_secrets_that_a_person_sets_in_gitlab() -> None:
    names = ("SIGN_KEY", "SKEIN_DRIVERS__GITLAB__TOKEN")
    start = reading(*names)
    comments = [line for line in text(start).splitlines() if line.startswith("#")]
    assert [line for line in comments if any(name in line for name in names)] == [
        f"#   {name}" for name in names
    ]
    # GitLab gives a job every variable of the project, so the job itself stays as it is.
    assert job(start) == job(OPENED)


def test_a_flow_without_a_secret_has_no_note() -> None:
    assert "CI/CD > Variables" in text(reading("SIGN_KEY"))
    assert "CI/CD > Variables" not in text(OPENED)


@pytest.mark.parametrize("name", ["", "A-B", "1A", "A B", "A\nscript: x", "A\n"])
def test_a_secret_that_no_variable_can_hold_is_refused(name: str) -> None:
    start = reading("SIGN_KEY", name)
    assert GitLabCI().accepts(start) is False
    with pytest.raises(ValueError, match="no name of a variable"):
        GitLabCI().write([start], PROJECT)


def test_the_file_says_how_to_include_it() -> None:
    assert f"local: {PATH}" in text(OPENED)


def test_a_line_without_the_module_of_its_step_is_accepted() -> None:
    assert GitLabCI().accepts(StartLine("flows/a.skein", "merge_request_opened", {})) is True


@pytest.mark.parametrize(
    "start",
    [
        StartLine("flows/a.skein", "merge_request_opened", SHOP, "steps.own:merge_request_opened"),
        StartLine("flows/a.skein", "pull_request_opened", {}, "skein_steps_github.a:b"),
        StartLine("flows/a.skein", "every", {"interval": 420}, EVERY_ID),  # not in cron
        StartLine("flows/a.skein", "every", {}, EVERY_ID),  # known in a run only
    ],
)
def test_a_line_that_gitlab_ci_cannot_start_is_refused(start: StartLine) -> None:
    assert GitLabCI().accepts(start) is False


@pytest.mark.parametrize(
    "flow",
    [
        "flows/a b.skein",
        "flows/a.skein\n  - curl example.com",
        "flows/$(id).skein",
        'flows/a".skein',
        "flows/a;id.skein",
        "../a.skein",
        "/srv/a.skein",
        "flows/-a.skein",
        "flows/a.skein\n",
        "",
    ],
)
def test_a_path_that_means_something_else_in_yaml_or_a_shell_is_refused(flow: str) -> None:
    start = StartLine(flow, OPENED.step, SHOP, OPENED.step_id)
    assert GitLabCI().accepts(start) is False
    with pytest.raises(ValueError, match="cannot go into"):
        GitLabCI().write([start], PROJECT)


def test_it_does_not_listen() -> None:
    with pytest.raises(NotImplementedError):
        GitLabCI().listen([], lambda event: None)


def test_the_core_finds_the_writer(tmp_path: Path) -> None:
    (tmp_path / "flows").mkdir()
    (tmp_path / "skein.toml").write_text('[skein]\nflows = "flows/"\n')
    (tmp_path / "flows" / "hourly.skein").write_text("FLOW: Hourly\n\n  START every 1 hour\n")
    files = Skein(tmp_path).triggers(["gitlab-ci"])
    assert not files.problems
    assert list(files) == [PATH]
    assert "uv run skein run flows/hourly.skein" in files[PATH]
