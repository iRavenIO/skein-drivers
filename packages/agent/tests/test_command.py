"""`CommandAgent` with small programs: nothing here needs a network or a model."""

from __future__ import annotations

import os
import shutil
import signal
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test, run_flow

from skein_drivers_agent import AgentState, CommandAgent
from skein_drivers_agent import folder as files

PROJECT = Path(__file__).parent / "project"
FORM = {"type": "object", "properties": {"n": {"type": "integer"}}, "required": ["n"]}
SECRET = "correct-horse-battery"


def agent(root: Path, program: str, **settings: Any) -> CommandAgent:
    """An agent whose program is this Python text. Each call is as a new process finds it."""
    (root / "program.py").write_text("import json, os, sys, time\n" + program)
    given = {"command": [sys.executable, "program.py"], "understands": ["form"], **settings}
    return driver_for_test(CommandAgent, root, given)


def ended(driver: CommandAgent, id: str, seconds: float = 20) -> AgentState:
    limit = time.monotonic() + seconds
    while time.monotonic() < limit:
        state = driver.state(id)
        if state.ended:
            return state
        time.sleep(0.05)
    raise AssertionError("the run did not end")


def until(there: Path, seconds: float = 20) -> None:
    limit = time.monotonic() + seconds
    while not there.exists():
        assert time.monotonic() < limit, f"{there} did not come"
        time.sleep(0.02)


def folder_of(root: Path, id: str) -> Path:
    return root / ".skein" / "agents" / id


def test_a_program_reads_the_task_and_gives_its_result(tmp_path: Path) -> None:
    program = """
asked = json.load(sys.stdin)
print(json.dumps({"result": asked, "cost": 3, "unit": "credits", "read": {"places": ["src/"]}}))
"""
    driver = agent(tmp_path, program, understands=["tools", "ceiling", "place"], profiles=["fast"])
    run = driver.start(
        "Look.", "k", tools=["git"], profile="fast", ceiling=5, place={"read": ["src/"]}
    )
    state = ended(driver, run.id)
    assert (state.status, state.cost, state.unit) == ("done", 3, "credits")
    assert state.read.places == ["src/"]
    assert state.result == {
        "id": run.id,
        "task": "Look.",
        "profile": "fast",
        "form": None,
        "tools": ["git"],
        "ceiling": 5,
        "place": {"read": ["src/"]},
    }


def test_the_state_works_from_another_process(tmp_path: Path) -> None:
    gate = tmp_path / "gate"
    program = """
while not os.path.exists("gate"):
    time.sleep(0.02)
print(json.dumps({"result": "over"}))
"""
    run = agent(tmp_path, program).start("Look.", "k")
    other = f"""
from pathlib import Path
from skein.testing import driver_for_test
from skein_drivers_agent import CommandAgent
driver = driver_for_test(CommandAgent, Path({str(tmp_path)!r}), {{"command": ["python3"]}})
print(driver.state({run.id!r}).status)
"""

    def asked() -> str:
        done = subprocess.run([sys.executable, "-c", other], capture_output=True, text=True)
        assert done.returncode == 0, done.stderr
        return done.stdout.strip()

    assert asked() == "running"
    gate.touch()
    ended(agent(tmp_path, program), run.id)
    assert asked() == "done"


def test_one_key_starts_one_program(tmp_path: Path) -> None:
    program = """
open(f"ran-{os.getpid()}", "w").close()
time.sleep(0.3)
print(json.dumps({"result": "over"}))
"""
    drivers = [agent(tmp_path, program) for _ in range(12)]
    with ThreadPoolExecutor(12) as pool:
        runs = list(pool.map(lambda driver: driver.start("Look.", "k"), drivers))
    assert len({run.id for run in runs}) == 1
    assert ended(drivers[0], runs[0].id).result == "over"
    assert drivers[0].start("Another task.", "k") == runs[0]  # also after the end
    time.sleep(0.3)
    assert len(list(tmp_path.glob("ran-*"))) == 1


def test_a_look_never_keeps_a_run_from_its_start(tmp_path: Path) -> None:
    driver = agent(tmp_path, 'print(json.dumps({"result": "over"}))')
    id = driver.start("Look.", "k").id
    ended(driver, id)
    run = folder_of(tmp_path, id)
    for name in (files.BEGUN, files.END):  # as if nothing had begun
        (run / name).unlink()
    with ThreadPoolExecutor(1) as pool:
        with files.held(run, 5) as mine:  # what `state` does for a moment
            assert mine
            again = pool.submit(driver.start, "Look.", "k")
            time.sleep(0.5)
        again.result()
    assert ended(driver, id).result == "over"


def test_a_run_goes_on_when_the_start_broke_off(tmp_path: Path) -> None:
    driver = agent(tmp_path, 'print(json.dumps({"result": "over"}))')
    id = driver.start("Look.", "k").id
    ended(driver, id)
    run = folder_of(tmp_path, id)
    for name in (files.BEGUN, files.END, files.OUT, files.ERR):  # as if nothing had begun
        (run / name).unlink()
    state = driver.state(id)
    assert state.failure is not None and state.failure.reason == "lost"
    driver.start("Look.", "k")
    assert ended(driver, id).result == "over"


def test_a_program_is_never_started_twice_after_a_crash(tmp_path: Path) -> None:
    driver = agent(
        tmp_path,
        """
open("ran", "a").write("x")
print(os.getppid(), file=sys.stderr, flush=True)
time.sleep(60)
""",
    )
    id = driver.start("Look.", "k").id
    run = folder_of(tmp_path, id)
    limit = time.monotonic() + 20
    while not (run / files.ERR).exists() or not (run / files.ERR).read_text().strip():
        assert time.monotonic() < limit
        time.sleep(0.02)
    os.kill(int((run / files.ERR).read_text()), signal.SIGKILL)  # the process beside the run
    state = ended(driver, id)
    assert state.failure is not None and state.failure.reason == "lost"
    driver.start("Look.", "k")
    assert driver.state(id).status == "failed"
    assert (tmp_path / "ran").read_text() == "x"


def test_a_stop_ends_the_program_and_what_it_has_started(tmp_path: Path) -> None:
    program = """
import subprocess
child = subprocess.Popen(["sleep", "60"])
with open("pid-new", "w") as file:
    file.write(str(child.pid))
os.rename("pid-new", "pid")
time.sleep(60)
"""
    driver = agent(tmp_path, program)
    id = driver.start("Look.", "k").id
    until(tmp_path / "pid")
    assert driver.state(id).status == "running"
    driver.stop(id)
    driver.stop(id)
    assert ended(driver, id).status == "stopped"
    child = int((tmp_path / "pid").read_text())
    limit = time.monotonic() + 10
    while True:
        try:
            os.kill(child, 0)
        except ProcessLookupError:
            break
        assert time.monotonic() < limit, "the child still runs"
        time.sleep(0.05)


def test_a_stop_changes_nothing_after_the_end(tmp_path: Path) -> None:
    driver = agent(tmp_path, 'print(json.dumps({"result": "over"}))')
    id = driver.start("Look.", "k").id
    ended(driver, id)
    driver.stop(id)
    assert driver.state(id).status == "done"


@pytest.mark.parametrize(
    ("program", "reason", "message"),
    [
        ("sys.exit('no model')", "exit", "ended with the code 1: no model"),
        ("print('hello')", "no_result", "the output is no JSON document: hello"),
        ("print('[]')", "no_result", "the output has only the members"),
        ("""print('{"result": 1, "more": 2}')""", "no_result", "has only the members"),
        ("""print('{"read": {"more": 2}}')""", "no_result", "members that are not known"),
        ("""print('{"result": {"n": "1"}}')""", "form_not_met", "$.n: '1' is not of type"),
        ("""print('{"result": "x" * 2}' * 9000)""", "no_result", "more than 1000 bytes"),
        (
            """print('{"failure": {"reason": "ceiling", "message": "No credits."}}')""",
            "ceiling",
            "No credits.",
        ),
    ],
)
def test_how_a_program_fails(tmp_path: Path, program: str, reason: str, message: str) -> None:
    driver = agent(tmp_path, program, max_output=1000)
    state = ended(driver, driver.start("Look.", "k", form=FORM).id)
    assert state.failure is not None
    assert (state.status, state.failure.reason) == ("failed", reason)
    assert message in state.failure.message


def test_an_agent_that_cannot(tmp_path: Path) -> None:
    said = '{"outcome": "cannot", "result": {"reason": "No file.", "missing": ["the file"]}}'
    driver = agent(tmp_path, f"print({said!r})")
    state = ended(driver, driver.start("Look.", "k", form=FORM).id)
    assert (state.status, state.outcome) == ("done", "cannot")
    assert state.result == {"reason": "No file.", "missing": ["the file"]}


def test_the_time_of_a_program(tmp_path: Path) -> None:
    driver = agent(tmp_path, "time.sleep(60)", timeout=0.3)
    state = ended(driver, driver.start("Look.", "k").id)
    assert state.failure is not None
    assert (state.failure.reason, state.failure.message) == (
        "timeout",
        "the program was stopped after 0.3 s",
    )


def test_what_a_binding_does_not_allow(tmp_path: Path) -> None:
    driver = agent(tmp_path, "", understands=[])
    for given, message in (
        ({"form": FORM}, "form is not in the setting understands"),
        ({"ceiling": 5}, "ceiling is not in the setting understands"),
        ({"profile": "fast"}, "'fast' is not in the setting profiles"),
    ):
        with pytest.raises(DriverError, match=message):
            driver.start("Look.", "k", **given)
    with pytest.raises(DriverError, match="CommandAgent has no answer"):
        driver.answer("0" * 32, "yes")
    missing = agent(tmp_path, "", command=["no-such-program-here"])
    with pytest.raises(DriverError, match="there is no program no-such-program-here on PATH"):
        missing.start("Look.", "k")
    assert not (tmp_path / ".skein").exists()
    for id in ("../../etc", "0" * 32, "a/b"):
        with pytest.raises(DriverError) as error:
            driver.state(id)
        assert error.value.kind == "not_found"


@pytest.mark.parametrize(
    "wrong",
    [{"command": []}, {"understands": ["wake"]}, {"env": ["A B"]}, {"timeout": 0}],
)
def test_wrong_settings(tmp_path: Path, wrong: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        agent(tmp_path, "", **wrong)


def test_the_environment_and_its_secret(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AGENT_KEY", SECRET)
    monkeypatch.setenv("NOT_LISTED", "x")
    program = """
open("seen", "w").write(",".join(sorted(os.environ)))
sys.exit("refused " + os.environ["AGENT_KEY"])
"""
    driver = agent(tmp_path, program, env=["PATH", "AGENT_KEY:secret"])
    id = driver.start("Look.", "k").id
    state = ended(agent(tmp_path, program, env=["PATH", "AGENT_KEY:secret"]), id)
    assert state.failure is not None
    assert SECRET not in state.failure.message and "refused ***" in state.failure.message
    seen = (tmp_path / "seen").read_text()
    assert "AGENT_KEY" in seen and "NOT_LISTED" not in seen
    for file in folder_of(tmp_path, id).iterdir():
        assert file.name == files.ERR or SECRET not in file.read_text()
    assert folder_of(tmp_path, id).stat().st_mode & 0o077 == 0


def test_the_flow_runs_with_a_program(tmp_path: Path) -> None:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root)
    result = run_flow(root / "flows" / "review.skein", {}, root=root)
    assert result.status == "passed", result.explain()
    assert result.outputs("review") == {
        "outcome": "form",
        "result": {"verdict": "good", "notes": 3},
        "cost": 2.0,
    }
