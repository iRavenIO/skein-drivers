"""The trigger writer `github-actions`: workflows of GitHub Actions that start the flows of a
project."""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Callable, Sequence
from typing import Any

from skein.sdk.triggers import EVERY_ID, ProjectInfo, StartLine, cron_of

FOLDER = ".github/workflows"
STEPS = "skein_steps_github"  # the package of the start steps
SHORTEST = 300  # GitHub starts a schedule every 5 minutes at most
FAILED = "workflow_run_failed"

# A flow's path goes into YAML, into a pattern and into a shell line. Every character of this set
# means itself in all of them; any other path is refused.
_PART = r"[A-Za-z0-9_.][A-Za-z0-9_.-]*"
SAFE_PATH = re.compile(rf"{_PART}(?:/{_PART})*")
PLAIN = re.compile(r"flows/([a-z0-9_-]+)\.skein")
VARIABLE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
TOKEN = "SKEIN_DRIVERS__GITHUB__TOKEN"  # its line, with a second choice, is in WORKFLOW

# What each start step of the package reads: docs/steps.md of skein-steps. `on`, and the `if` of
# the job, which spares a job that the start step would skip.
EVENTS = {
    "pull_request_opened": ("  pull_request:\n    types: [opened]\n", ""),
    "pull_request_merged": (
        "  pull_request:\n    types: [closed]\n",
        "    if: github.event.pull_request.merged == true\n",
    ),
    # Every workflow but those written for this event: one would start itself, or two of them
    # each other, again and again.
    FAILED: (
        '  workflow_run:\n    workflows: ["**", {excluded}]\n    types: [completed]\n',
        "    if: >-\n"
        '      contains(fromJSON(\'["failure", "timed_out", "startup_failure"]\'),\n'
        "      github.event.workflow_run.conclusion)\n",
    ),
}

WORKFLOW = """\
# Starts the flow {flow}. Written by the trigger writer `github-actions`.
# Do not edit: it is written again from the flow. Under `env` are the secrets that the flow can
# read. Set their values in the settings of the repository. One without a value is empty.
name: {name}

on:
{on}
permissions:
  contents: read
  checks: read
  issues: write
  pull-requests: write

jobs:
  skein:
{condition}    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: astral-sh/setup-uv@v6
      - name: Install
        run: uv sync
      - name: Run the flow
        env:
          SKEIN_DRIVERS__GITHUB__TOKEN: ${{{{ secrets.SKEIN_DRIVERS__GITHUB__TOKEN || github.token }}}}
{secrets}        run: |
          status=0
          uv run skein run {flow} || status=$?
          # 3: the run waits for a person. 5: passed with problems.
          if [ "$status" -eq 3 ] || [ "$status" -eq 5 ]; then
            echo "::warning::skein run ended with exit status $status"
            status=0
          fi
          exit "$status"
"""  # noqa: E501


class GitHubActions:
    """Write the workflows of GitHub Actions that start the flows of a project.

    Each flow that a pull request, a failed workflow run or a schedule starts gets a file of its
    own, `.github/workflows/skein-<flow>.yml`. GitHub runs a schedule, and a workflow that follows
    another one, only when the file is on the default branch."""

    name = "github-actions"

    def accepts(self, start: StartLine) -> bool:
        named = all(VARIABLE.fullmatch(name) for name in start.secrets)
        return _safe(start.flow) and named and _on(start, "UTC") is not None

    def write(self, starts: Sequence[StartLine], project: ProjectInfo) -> dict[str, str]:
        handlers = sorted(
            {
                f"skein {start.flow}"
                for start in starts
                if start.step == FAILED and self.accepts(start)
            }
        )
        return {_path(start.flow): _workflow(start, project, handlers) for start in starts}

    def listen(
        self, starts: Sequence[StartLine], on_event: Callable[[dict[str, Any]], None]
    ) -> None:
        raise NotImplementedError("GitHub Actions starts the flows; nothing listens")


def _safe(flow: str) -> bool:
    return SAFE_PATH.fullmatch(flow) is not None and ".." not in flow.split("/")


def _path(flow: str) -> str:
    """`flows/review.skein` -> `skein-review.yml`. Any other path gets a part of its hash, so that
    two flows never have the same file, whatever the other flows are."""
    if plain := PLAIN.fullmatch(flow):
        return f"{FOLDER}/skein-{plain[1]}.yml"
    words = re.sub(r"[^A-Za-z0-9_-]", "-", flow.removeprefix("flows/").removesuffix(".skein"))
    return f"{FOLDER}/skein-{words}-{hashlib.sha256(flow.encode()).hexdigest()[:8]}.yml"


def _on(start: StartLine, timezone: str) -> tuple[str, str] | None:
    """The events of the workflow and the condition of its job; None for a line that GitHub Actions
    cannot start."""
    if start.step in EVENTS:
        module = start.step_id.partition(":")[0].partition(".")[0]
        return EVENTS[start.step] if module in ("", STEPS) else None
    cron = cron_of(start)
    if cron is None:
        return None
    if start.step_id == EVERY_ID and float(start.params["interval"]) < SHORTEST:
        return None
    zone = "" if timezone == "UTC" else f"      timezone: {json.dumps(timezone)}\n"
    return f'  schedule:\n    - cron: "{cron}"\n{zone}', ""


def _workflow(start: StartLine, project: ProjectInfo, handlers: list[str]) -> str:
    if not _safe(start.flow):
        raise ValueError(f"the path {start.flow!r} cannot go into a workflow")
    found = _on(start, project.timezone)
    if found is None:
        raise ValueError(f"GitHub Actions cannot start {start.flow} as its START line says")
    on, condition = found
    name = f"skein {start.flow}"
    return WORKFLOW.format(
        flow=start.flow,
        name=name,
        on=on.replace("{excluded}", ", ".join(f'"!{handler}"' for handler in handlers)),
        condition=condition,
        secrets="".join(_secret(variable) for variable in start.secrets if variable != TOKEN),
    )


def _secret(variable: str) -> str:
    if not VARIABLE.fullmatch(variable):
        raise ValueError(f"the secret {variable!r} is no name of a variable")
    return f"          {variable}: ${{{{ secrets.{variable} }}}}\n"
