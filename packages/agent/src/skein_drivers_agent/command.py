"""`CommandAgent`: a program on the machine of the worker is the agent (docs/agent.md)."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any

from skein import Settings, setting
from skein.sdk.driver import DriverError
from skein.sdk.fakes import build_value

from skein_drivers_agent import folder as files
from skein_drivers_agent.contract import (
    OPTIONAL,
    Agent,
    AgentFailure,
    AgentRun,
    AgentState,
    refuse,
)
from skein_drivers_agent.forms import check_form, checked

VARIABLE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(:secret)?")
ID = re.compile(r"[0-9a-f]{32}")
MEMBERS = {"result", "outcome", "cost", "unit", "read", "failure"}
START_S = 30.0  # the process beside the run has to be there by then


class CommandAgent(Agent):
    """Starts a program that reads the task as JSON and writes its result as JSON."""

    features = frozenset(OPTIONAL)

    class Config(Settings):
        command: list[str] = setting(doc="The program and its arguments, without a shell.")
        understands: list[str] = setting(
            [],
            doc="What the program does with more than a task: form, tools, ceiling, place.",
        )
        profiles: list[str] = setting([], doc="The profiles that the program knows.")
        folder: str = setting(
            ".skein/agents", doc="Where the runs are kept. A later job has to find it there."
        )
        env: list[str] = setting(
            ["PATH", "HOME"],
            variables=True,
            doc="The variables the program gets, by name; NAME:secret is masked in the output.",
        )
        timeout: float = setting(3600.0, doc="Seconds before the program is stopped.")
        max_output: int = setting(10_000_000, doc="The most bytes that a result may have.")

        def __post_init__(self) -> None:
            if not self.command or not self.command[0]:
                raise ValueError("command is the program and its arguments")
            if unknown := set(self.understands) - set(OPTIONAL):
                raise ValueError(
                    f"understands holds {', '.join(sorted(unknown))}; it may hold "
                    f"{', '.join(OPTIONAL)}"
                )
            for entry in self.env:
                if not VARIABLE.fullmatch(entry):
                    raise ValueError(f"env holds {entry!r}: an entry is NAME or NAME:secret")
            if self.timeout <= 0 or self.max_output < 1:
                raise ValueError("timeout is above 0, and max_output is 1 or more")

    config: Config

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
        given = {"form": form, "tools": tools, "ceiling": ceiling, "place": place}
        for name, value in given.items():
            if value is not None and name not in self.config.understands:
                raise refuse(f"{name} is not in the setting understands of this binding")
        if profile is not None and profile not in self.config.profiles:
            raise refuse(f"{profile!r} is not in the setting profiles of this binding")
        if form is not None:
            check_form(form)
        environment = self._environment()
        command = [self._program(environment), *self.config.command[1:]]
        id = hashlib.sha256(key.encode()).hexdigest()[:32]
        run = self._folder() / id
        run.mkdir(mode=0o700, parents=True, exist_ok=True)
        asked = {"id": id, "task": task, "profile": profile, **given}
        files.write_once(run / files.IN, asked)
        new = files.write_once(
            run / files.TASK,
            {
                "command": command,
                "cwd": str(self.project_root or Path.cwd()),
                "timeout": self.config.timeout,
                "form": files.read(run / files.IN)["form"],
            },
        )
        self.usage(new=new)
        self._go_on(run, environment)
        return AgentRun(id, Path(command[0]).name)

    def state(self, id: str) -> AgentState:
        run = self._run(id)
        end = files.read(run / files.END)
        if end is None:
            with files.held(run) as free:
                alive = not free
            end = files.read(run / files.END)  # it may have ended between the two looks
            if end is None and alive:
                return AgentState("running")
        if end is None:
            return _failed("lost", "the program is gone, and nobody knows how it ended")
        if "stopped" in end:
            return AgentState("stopped")
        if "timeout" in end:
            return _failed("timeout", f"the program was stopped after {end['timeout']:g} s")
        if "not_started" in end:
            return _failed("not_started", f"the program did not start: {end['not_started']}")
        if end["code"] != 0:
            self._environment()  # its secrets are masked from here on
            said = self.excerpt(_tail(run / files.ERR))
            return _failed("exit", f"the program ended with the code {end['code']}: {said}")
        return self._result(run)

    def answer(self, id: str, text: str) -> None:
        raise refuse("a program asks nothing, so no run of CommandAgent waits for an answer")

    def stop(self, id: str) -> None:
        (self._run(id) / files.STOP).touch()

    def _result(self, run: Path) -> AgentState:
        self._environment()
        if (run / files.OUT).stat().st_size > self.config.max_output:
            return _failed("no_result", f"the result has more than {self.config.max_output} bytes")
        text = (run / files.OUT).read_text(encoding="utf-8", errors="replace")
        try:
            found = json.loads(text)
        except ValueError:
            return _failed("no_result", f"the output is no JSON document: {self.excerpt(text)}")
        if not isinstance(found, dict) or found.keys() - MEMBERS:
            return _failed("no_result", f"the output has only the members {', '.join(MEMBERS)}")
        try:
            state: AgentState = build_value({**found, "status": "done"}, AgentState)
        except TypeError:
            return _failed("no_result", "a member of the output has members that are not known")
        if state.failure is not None:
            return replace(state, status="failed", result=None, outcome=None)
        return checked(state, files.read(run / files.TASK)["form"])

    def _go_on(self, run: Path, environment: dict[str, str]) -> None:
        """Start the process beside the run. If one is there, or was there, the new one ends."""
        if (run / files.BEGUN).exists() or (run / files.END).exists():
            return
        try:
            subprocess.run(
                [sys.executable, "-I", "-m", "skein_drivers_agent.beside", str(run)],
                env=environment,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,  # the end of the job does not end the run
                timeout=START_S,
                check=True,
            )
        except (OSError, subprocess.SubprocessError) as error:
            raise DriverError(
                f"the process beside the run did not start: {type(error).__name__}",
                kind="unavailable",
            ) from None

    def _environment(self) -> dict[str, str]:
        found: dict[str, str] = {}
        for entry in self.config.env:
            name, _, secret = entry.partition(":")
            if name not in os.environ:
                raise refuse(f"env lists {name}, which is not set in this process")
            found[name] = os.environ[name]
            if secret and found[name]:
                self.secret(found[name])
        return found

    def _program(self, environment: dict[str, str]) -> str:
        """The file of the program. A name is looked for in the absolute folders of PATH only."""
        name = self.config.command[0]
        if os.path.isabs(name):
            return name
        folders = [
            one for one in environment.get("PATH", "").split(os.pathsep) if os.path.isabs(one)
        ]
        found = shutil.which(name, path=os.pathsep.join(folders))
        if found is None:
            raise refuse(f"there is no program {name} on PATH")
        return found

    def _folder(self) -> Path:
        return Path(self.project_root or Path.cwd(), self.config.folder).absolute()

    def _run(self, id: str) -> Path:
        run = self._folder() / id
        if not ID.fullmatch(id) or not (run / files.TASK).exists():
            raise DriverError(f"there is no run {id[:40]}", kind="not_found")
        return run


def _failed(reason: str, message: str) -> AgentState:
    return AgentState("failed", failure=AgentFailure(reason, message))


def _tail(path: Path, size: int = 2000) -> str:
    with path.open("rb") as file:
        file.seek(max(0, path.stat().st_size - size))
        return file.read().decode("utf-8", "replace")
