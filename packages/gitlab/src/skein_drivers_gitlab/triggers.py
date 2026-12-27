"""The trigger writer `gitlab-ci`: jobs of GitLab CI that start the flows of a project."""

from __future__ import annotations

import re
from collections.abc import Callable, Sequence
from typing import Any

from skein.sdk.triggers import ProjectInfo, StartLine, cron_of

PATH = ".gitlab/skein.gitlab-ci.yml"
STEPS = "skein_steps_gitlab"  # the package of the start steps

# A flow's path goes into YAML, into a rule and into a shell line. Every character of this set
# means itself in all of them; any other path is refused.
_PART = r"[A-Za-z0-9_.][A-Za-z0-9_.-]*"
SAFE_PATH = re.compile(rf"{_PART}(?:/{_PART})*")
VARIABLE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

HEAD = f"""\
# Starts the flows of this project from GitLab CI. Written by the trigger writer `gitlab-ci`.
# Do not edit: write the START lines of the flows. To use it, put this into .gitlab-ci.yml:
#
#   include:
#     - local: {PATH}
#
# To change how the jobs run, write `.skein-flow:` into .gitlab-ci.yml with the keys that are
# different, such as `stage`, `image` or `before_script`. GitLab puts both together.
.skein-flow:
  stage: test
  image: ghcr.io/astral-sh/uv:python3.12-bookworm
  before_script:
    - uv sync
  # Exit status 3: the run waits for a person. 5: passed with problems. The job shows a warning.
  allow_failure:
    exit_codes: [3, 5]
"""

# What each start step of the package reads: docs/steps.md of skein-steps.
EVENTS = {
    "merge_request_opened": """\
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
""",
    # GitLab CI has no variable for a merge. This finds the message that GitLab writes; the start
    # step reads it in full.
    "merge_request_merged": """\
  rules:
    - if: '$CI_PIPELINE_SOURCE == "push" && $CI_COMMIT_BRANCH && $CI_COMMIT_MESSAGE =~ /See merge request /'
""",  # noqa: E501
    # `.post` comes after every other stage, and a pipeline with nothing else does not run.
    "pipeline_failed": """\
  stage: .post
  rules:
    - when: on_failure
  variables:
    SKEIN_PIPELINE_STATUS: failed
""",
}


class GitLabCI:
    """Write the jobs of GitLab CI that start the flows of a project.

    One file, `.gitlab/skein.gitlab-ci.yml`, has a job for each flow that a merge request, a failed
    pipeline or a schedule starts. The project includes it in its `.gitlab-ci.yml`. A person makes
    each schedule in GitLab, and sets the secrets; the file says which."""

    name = "gitlab-ci"

    def accepts(self, start: StartLine) -> bool:
        if not _safe(start.flow) or not all(VARIABLE.fullmatch(name) for name in start.secrets):
            return False
        return _event(start) is not None or cron_of(start) is not None

    def write(self, starts: Sequence[StartLine], project: ProjectInfo) -> dict[str, str]:
        if not starts:
            return {}
        ordered = sorted(starts, key=lambda start: start.flow)
        return {PATH: "\n".join([HEAD, *(_job(start, project) for start in ordered)])}

    def listen(
        self, starts: Sequence[StartLine], on_event: Callable[[dict[str, Any]], None]
    ) -> None:
        raise NotImplementedError("GitLab CI starts the flows; nothing listens")


def _safe(flow: str) -> bool:
    return SAFE_PATH.fullmatch(flow) is not None and ".." not in flow.split("/")


def _event(start: StartLine) -> str | None:
    """The keys of the job for a start step of the package; None for any other step."""
    ours = not start.step_id or start.step_id.partition(":")[0].partition(".")[0] == STEPS
    return EVENTS.get(start.step) if ours else None


def _job(start: StartLine, project: ProjectInfo) -> str:
    flow = start.flow
    if not _safe(flow):
        raise ValueError(f"the path {flow!r} cannot go into a CI file")
    note, keys = "", _event(start)
    if keys is None:
        cron = cron_of(start)
        if cron is None:
            raise ValueError(f"GitLab CI cannot start {flow} as its START line says")
        note = (
            "# Make this schedule in GitLab, under Build > Pipeline schedules:\n"
            f"#   interval pattern {cron}, cron time zone {project.timezone},\n"
            f"#   variable SKEIN_FLOW = {flow}\n"
        )
        rule = f'$CI_PIPELINE_SOURCE == "schedule" && $SKEIN_FLOW == "{flow}"'
        keys = f"  rules:\n    - if: '{rule}'\n"
    note += _secrets(start.secrets)
    return (
        f"{note}skein {flow}:\n  extends: .skein-flow\n{keys}"
        f"  script:\n    - uv run skein run {flow}\n"
    )


def _secrets(names: Sequence[str]) -> str:
    """Only a note: GitLab gives a job every variable of the project."""
    for name in names:
        if not VARIABLE.fullmatch(name):
            raise ValueError(f"the secret {name!r} is no name of a variable")
    if not names:
        return ""
    head = "# The secrets that this flow can read. Set them under Settings > CI/CD > Variables:\n"
    return head + "".join(f"#   {name}\n" for name in names)
