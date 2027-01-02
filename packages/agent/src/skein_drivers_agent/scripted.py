"""`ScriptedAgent`: the fake. Its runs go as a script says, and it has every feature."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

import yaml
from skein.sdk.driver import DriverError
from skein.sdk.fakes import build_value

from skein_drivers_agent.contract import Agent, AgentRun, AgentState, refuse
from skein_drivers_agent.forms import check_form, checked

State = Mapping[str, Any]


@dataclass
class _Run:
    script: list[AgentState]
    form: dict[str, Any] | None
    at: int = 0
    asks: int = 0
    answers: list[str] = field(default_factory=list)


class ScriptedAgent(Agent):
    """Runs that go as a script says, for the tests of a flow.

    `runs` has one list of states for each run, in the order of the starts; the last list
    serves every later one. Each ask of `state` gives the next state. The last one stays, and
    `waiting` stays until an answer comes. Without a cost in the script, each ask costs 1."""

    scripted = True

    def __init__(self, runs: Sequence[Sequence[State]]) -> None:
        super().__init__()
        if not runs or not all(runs):
            raise ValueError("a script has one run or more, and each run one state or more")
        self._scripts = [[build_value(dict(one), AgentState) for one in run] for run in runs]
        self._runs: dict[str, _Run] = {}
        self._keys: dict[str, str] = {}

    @classmethod
    def from_yaml(cls, path: str | Path) -> ScriptedAgent:
        """The script under `runs` in a file."""
        return cls(yaml.safe_load(Path(path).read_text(encoding="utf-8"))["runs"])

    @property
    def started(self) -> int:
        """How many runs there are."""
        return len(self._runs)

    def answers(self, id: str) -> list[str]:
        """The answers that a run got."""
        return list(self._run(id).answers)

    def start(
        self,
        task: str,
        key: str,
        *,
        form: dict[str, Any] | None = None,
        tools: list[str] | None = None,
        profile: str | None = None,
        ceiling: float | None = None,
        place: dict[str, list[str]] | None = None,
    ) -> AgentRun:
        if form is not None:
            check_form(form)
        if key not in self._keys:
            script = self._scripts[min(len(self._runs), len(self._scripts) - 1)]
            self._keys[key] = f"run-{len(self._runs) + 1}"
            self._runs[self._keys[key]] = _Run(script, form)
        return AgentRun(self._keys[key], "scripted")

    def state(self, id: str) -> AgentState:
        run = self._run(id)
        now = run.script[run.at]
        if not now.ended:
            run.asks += 1
        if now.status == "running" and run.at < len(run.script) - 1:
            run.at += 1
        if now.cost is None:
            now = replace(now, cost=float(run.asks), unit="asks")
        return checked(now, run.form)

    def answer(self, id: str, text: str) -> None:
        run = self._run(id)
        if run.script[run.at].status != "waiting":
            raise refuse(f"the run {id} waits for nothing")
        run.answers.append(text)
        run.at = min(run.at + 1, len(run.script) - 1)

    def stop(self, id: str) -> None:
        run = self._run(id)
        if not run.script[run.at].ended:
            run.script, run.at = [AgentState("stopped")], 0

    def _run(self, id: str) -> _Run:
        if id not in self._runs:
            raise DriverError(f"there is no run {id}", kind="not_found")
        return self._runs[id]
