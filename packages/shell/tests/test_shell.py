"""The `shell` driver with real commands: scripts that each test writes."""

from __future__ import annotations

import base64
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import pytest
from skein import Driver, Skein
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test, fake

from skein_drivers_shell import LocalShell, Shell

FIXTURE = Path(__file__).parents[1] / "fixtures" / "shell.yaml"
SECRET = "s3cret/value+1"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeShell = contract_suite(Shell, lambda: fake(Shell, from_yaml=FIXTURE))


@pytest.fixture
def tool(tmp_path: Path) -> str:
    """A command that runs the Python code in its first argument."""
    path = tmp_path / "bin" / "tool"
    path.parent.mkdir()
    path.write_text(f'#!/bin/sh\nexec "{sys.executable}" -c "$@"\n')
    path.chmod(0o755)
    return str(path)


def make(root: Path, tool: str, **settings: Any) -> LocalShell:
    given = {"allow_run": [tool], "allow_read": [tool], **settings}
    return driver_for_test(LocalShell, root=root, settings=given)


def flags(contract: type[Driver]) -> dict[str, str]:
    return {
        c.name: "read_only" if c.read_only else "idempotent" if c.idempotent else ""
        for c in contract.contract().capabilities
    }


def test_the_flag_of_every_capability() -> None:
    # A wrong flag makes the core repeat a command that must not be repeated.
    assert flags(Shell) == {"run": "", "read": "read_only"}


# ---- what may run -------------------------------------------------------------------------


@pytest.mark.parametrize("capability", ["run", "read"])
def test_a_command_that_is_not_listed_is_refused(
    tmp_path: Path, tool: str, capability: str
) -> None:
    mark = tmp_path / "mark"
    code = f"open({str(mark)!r}, 'w')"
    shell = make(tmp_path, tool, **{f"allow_{capability}": []})
    with pytest.raises(DriverError) as error:
        getattr(shell, capability)(tool, [code])
    assert error.value.kind == "invalid_request"
    assert f"allow_{capability}" in error.value.message
    assert not mark.exists()


def test_nothing_is_allowed_without_a_setting(tmp_path: Path) -> None:
    shell = driver_for_test(LocalShell, root=tmp_path)
    for call in (shell.run, shell.read):
        with pytest.raises(DriverError):
            call("ls", [])


def test_each_list_is_for_its_own_capability(tmp_path: Path, tool: str) -> None:
    shell = make(tmp_path, tool, allow_read=["ls"])
    assert shell.run(tool, ["pass"])["code"] == 0
    with pytest.raises(DriverError):
        shell.run("ls", [])
    with pytest.raises(DriverError):
        shell.read(tool, ["pass"])


def test_a_name_is_found_on_the_path_and_a_path_is_another_command(
    tmp_path: Path, tool: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PATH", str(Path(tool).parent), prepend=os.pathsep)
    shell = make(tmp_path, tool, allow_run=["tool"])
    assert shell.run("tool", ["print(1)"])["stdout"] == "1\n"
    with pytest.raises(DriverError):
        shell.run(tool, ["print(1)"])


def test_a_command_in_the_work_folder_is_never_taken(
    tmp_path: Path, tool: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A folder that a flow checked out may hold a file with the name of an allowed command.
    monkeypatch.chdir(Path(tool).parent)
    for path in ("", ".", f".{os.pathsep}/nowhere"):
        monkeypatch.setenv("PATH", path)
        with pytest.raises(DriverError, match="there is no command"):
            make(tmp_path, tool, allow_run=["tool"]).run("tool", ["1"], cwd=str(Path(tool).parent))


@pytest.mark.parametrize(
    "entry", ["*", "git*", "./git", "bin/git", "", "~/git", "git status", "a?"]
)
def test_an_entry_is_a_name_or_an_absolute_path(tmp_path: Path, entry: str) -> None:
    for name in ("allow_run", "allow_read"):
        with pytest.raises(ValueError, match=name):
            driver_for_test(LocalShell, root=tmp_path, settings={name: [entry]})


# ---- the arguments ------------------------------------------------------------------------


def test_an_argument_with_shell_characters_stays_one_argument(tmp_path: Path, tool: str) -> None:
    odd = ["a b", "; echo x", "$(id)", "`id`", "*", "$HOME", "x > y", "'\"", "a\nb", "&&", ""]
    code = "import sys, json; print(json.dumps(sys.argv[1:]))"
    found = make(tmp_path, tool).run(tool, [code, *odd])
    assert json.loads(found["stdout"]) == odd


@pytest.mark.parametrize("args", ["one text", ["a", 1], [None], ["nul\0"]])
def test_arguments_that_are_no_list_of_texts_are_refused(
    tmp_path: Path, tool: str, args: Any
) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path, tool).run(tool, args)
    assert error.value.kind == "invalid_request"


# ---- the environment ----------------------------------------------------------------------


def test_the_environment_holds_only_the_listed_names(
    tmp_path: Path, tool: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("GIVEN", "yes")
    monkeypatch.setenv("NOT_GIVEN", "no")
    code = "import os, json; print(json.dumps(dict(os.environ)))"
    found = json.loads(make(tmp_path, tool, env=["GIVEN"]).run(tool, [code])["stdout"])
    # The shell of the script, Python and macOS add some of their own.
    added = {"PWD", "SHLVL", "_", "LC_CTYPE", "__CF_USER_TEXT_ENCODING", "OLDPWD"}
    assert {name: value for name, value in found.items() if name not in added} == {"GIVEN": "yes"}


def test_a_listed_name_that_is_not_there_is_an_error(tmp_path: Path, tool: str) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path, tool, env=["NOT_THERE_AT_ALL:secret"]).run(tool, ["pass"])
    assert error.value.kind == "invalid_request"
    assert "NOT_THERE_AT_ALL" in error.value.message


@pytest.mark.parametrize("entry", ["A=1", "", "A:hidden", "1A", "A B"])
def test_an_entry_of_env_is_a_name(tmp_path: Path, tool: str, entry: str) -> None:
    with pytest.raises(ValueError, match="env"):
        make(tmp_path, tool, env=[entry])


# ---- the answer ---------------------------------------------------------------------------


def test_the_code_and_both_outputs(tmp_path: Path, tool: str) -> None:
    code = "import sys; print('out'); print('err', file=sys.stderr); sys.exit(3)"
    assert make(tmp_path, tool).read(tool, [code]) == {
        "code": 3,
        "stdout": "out\n",
        "stderr": "err\n",
    }


def test_the_input_and_the_folder(tmp_path: Path, tool: str) -> None:
    (tmp_path / "sub").mkdir()
    code = "import sys, os; print(sys.stdin.read(), os.getcwd())"
    shell = make(tmp_path, tool)
    assert shell.run(tool, [code], cwd="sub", stdin="hé")["stdout"] == (
        f"hé {(tmp_path / 'sub').resolve()}\n"
    )
    assert shell.run(tool, [code])["stdout"] == f" {tmp_path.resolve()}\n"
    with pytest.raises(DriverError) as error:
        shell.run(tool, [code], cwd="nowhere")
    assert error.value.kind == "invalid_request"


def test_a_command_that_does_not_read_its_input(tmp_path: Path, tool: str) -> None:
    assert make(tmp_path, tool).run(tool, ["pass"], stdin="x" * 1_000_000)["code"] == 0


def test_the_output_is_cut_and_the_record_says_so(tmp_path: Path, tool: str) -> None:
    shell = make(tmp_path, tool, max_output=10)
    records: list[Any] = []
    shell.recorder = lambda *given: records.append(given)
    found = shell.run(tool, ["print('é' * 9, end=''); import sys; sys.stderr.write('ok')"])
    # 10 bytes hold five letters of two bytes each
    assert (found["stdout"], found["stderr"]) == ("é" * 5, "ok")
    assert "truncated" in str(records)
    assert "cut" in str(shell.log.records)  # type: ignore[union-attr]
    assert make(tmp_path, tool, max_output=9).run(tool, ["print('é' * 9)"])["stdout"] == "é" * 4


def test_output_that_is_not_text(tmp_path: Path, tool: str) -> None:
    code = r"import sys; sys.stdout.buffer.write(b'a\xffb')"
    assert make(tmp_path, tool).run(tool, [code])["stdout"] == "a\ufffdb"


# ---- secrets ------------------------------------------------------------------------------


def test_a_secret_is_masked_in_both_outputs(
    tmp_path: Path, tool: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("KEY", SECRET)
    monkeypatch.setenv("PLAIN", "shown")
    code = (
        "import os, sys, base64, urllib.parse as u; k = os.environ['KEY'];"
        "print(k, base64.b64encode(k.encode()).decode(), u.quote(k, safe=''), os.environ['PLAIN']);"
        "sys.stderr.write(k)"
    )
    found = make(tmp_path, tool, env=["KEY:secret", "PLAIN"]).run(tool, [code])
    assert found == {"code": 0, "stdout": "*** *** *** shown\n", "stderr": "***"}


@pytest.mark.parametrize("size", range(1, 40))
def test_a_cut_never_leaves_a_part_of_a_secret(
    tmp_path: Path, tool: str, monkeypatch: pytest.MonkeyPatch, size: int
) -> None:
    monkeypatch.setenv("KEY", SECRET)
    code = "import os; print('12345' + os.environ['KEY'] * 2 + 'end', end='')"
    shell = make(tmp_path, tool, env=["KEY:secret"], max_output=size)
    found = shell.run(tool, [code])["stdout"]
    assert "12345******end".startswith(found)


def test_a_secret_of_several_lines(
    tmp_path: Path, tool: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("KEY", "-----BEGIN-----\nabcdefghijk\nlmnopqrstuv\n-----END-----\n")
    code = "import os; print(os.environ['KEY'].splitlines()[2])"
    assert make(tmp_path, tool, env=["KEY:secret"]).run(tool, [code])["stdout"] == "***\n"


def test_no_argument_is_in_an_error_or_a_record(tmp_path: Path, tool: str) -> None:
    shell = make(tmp_path, tool)
    records: list[Any] = []
    shell.recorder = lambda *given: records.append(given)
    with pytest.raises(DriverError) as error:
        shell.run(tool, ["import time; time.sleep(30)", SECRET], timeout=0.2)
    assert SECRET not in error.value.message
    ((call, failure),) = records
    # The core holds the arguments of the running call itself. The rest is what the driver told.
    assert SECRET in call.request.pop("args")
    assert SECRET not in f"{call} {failure!r} {failure.data}"
    assert base64.b64encode(SECRET.encode()).decode() not in f"{call} {failure!r} {failure.data}"


# ---- the time -----------------------------------------------------------------------------


@pytest.mark.parametrize("ignores", [False, True])
def test_a_command_that_takes_too_long_is_stopped(
    tmp_path: Path, tool: str, ignores: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("skein_drivers_shell.local.GRACE_S", 0.3)
    mark = tmp_path / "pid"
    code = (
        "import os, signal, time;"
        + ("signal.signal(signal.SIGTERM, signal.SIG_IGN);" if ignores else "")
        + f"open({str(mark)!r}, 'w').write(str(os.getpid())); time.sleep(30)"
    )
    started = time.monotonic()
    with pytest.raises(DriverError) as error:
        make(tmp_path, tool).run(tool, [code], timeout=1)
    assert time.monotonic() - started < 10
    assert error.value.kind == "timeout"
    with pytest.raises(ProcessLookupError):
        os.kill(int(mark.read_text()), 0)


def test_the_setting_is_the_time_limit_without_an_argument(tmp_path: Path, tool: str) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path, tool, timeout=0.3).read(tool, ["import time; time.sleep(30)"])
    assert error.value.kind == "timeout"


@pytest.mark.parametrize("wrong", [{"timeout": 0}, {"max_output": 0}])
def test_a_setting_that_makes_no_sense(tmp_path: Path, tool: str, wrong: dict[str, int]) -> None:
    with pytest.raises(ValueError):
        make(tmp_path, tool, **wrong)


def test_a_child_that_stays_does_not_hold_the_call(tmp_path: Path, tool: str) -> None:
    code = "import subprocess; subprocess.Popen(['/bin/sleep', '60']); print('done')"
    started = time.monotonic()
    assert make(tmp_path, tool).run(tool, [code])["stdout"] == "done\n"
    assert time.monotonic() - started < 30


def test_a_file_that_cannot_run(tmp_path: Path) -> None:
    for name in ("gone", "plain"):
        path = tmp_path / name
        if name == "plain":
            path.write_text("no program")
        with pytest.raises(DriverError) as error:
            make(tmp_path, str(path)).run(str(path), [])
        assert error.value.kind == "invalid_request"


# ---- in a flow ----------------------------------------------------------------------------


@pytest.fixture
def project(tmp_path: Path, tool: str) -> Path:
    """A project whose step names no variable; the binding does."""
    for folder in ("steps", "flows", "config/drivers"):
        (tmp_path / folder).mkdir(parents=True)
    (tmp_path / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.shell]\nuse = "skein_drivers_shell:LocalShell"\n'
    )
    (tmp_path / "config" / "drivers" / "shell.yaml").write_text(
        f'allow_run: ["{tool}"]\nenv: [GIVEN, "DEPLOY_KEY:secret"]\n'
    )
    code = "import os; print(os.environ['GIVEN'], os.environ['DEPLOY_KEY'])"
    (tmp_path / "steps" / "pages.py").write_text(
        "from skein import Result, then\n\n\n"
        '@then("the pages are published", drivers={"shell": ["run"]},\n'
        '      outputs={"said": str, "seen": bool})\n'
        "def publish(ctx):\n"
        '    """Publish the pages."""\n'
        f"    done = ctx.drivers.shell.run({tool!r}, [{code!r}])\n"
        '    seen = "DEPLOY_KEY" in ctx.env\n'
        '    return Result(done["code"], outputs={"said": done["stdout"], "seen": seen})\n'
    )
    (tmp_path / "flows" / "pages.skein").write_text(
        "FLOW: Pages\n\n  SCENARIO: Main\n    THEN the pages are published\n      AS [pages]\n"
    )
    return tmp_path


def test_the_step_does_not_name_the_variables(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("GIVEN", "yes")
    monkeypatch.setenv("DEPLOY_KEY", SECRET)
    run = Skein(project).run("flows/pages.skein", executor="local")
    assert run.status == "passed", run.explain()
    assert run.outputs("pages") == {"said": "yes ***\n", "seen": False}
    assert run.dir is not None
    files = [path for path in Path(run.dir).rglob("*") if path.is_file()]
    assert files
    assert not [path for path in files if SECRET.encode() in path.read_bytes()]


@pytest.mark.parametrize("works", [True, False])
def test_no_argument_is_in_the_call_records_of_a_run(
    project: Path, monkeypatch: pytest.MonkeyPatch, works: bool
) -> None:
    monkeypatch.setenv("GIVEN", "yes")
    monkeypatch.setenv("DEPLOY_KEY", SECRET)
    if not works:
        (project / "config" / "drivers" / "shell.yaml").write_text("allow_run: []\n")
    run = Skein(project).run("flows/pages.skein", executor="local")
    assert run.status == ("passed" if works else "failed"), run.explain()
    assert run.dir is not None
    (records,) = Path(run.dir).rglob("calls.jsonl")
    (call,) = [json.loads(line) for line in records.read_text().splitlines()]
    assert (call["capability"], call["outcome"]) == ("run", "ok" if works else "error")
    assert "os.environ" not in records.read_text()  # a part of the argument


def test_a_variable_that_is_not_set_stops_the_run_before_it_starts(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("GIVEN", "yes")
    monkeypatch.delenv("DEPLOY_KEY", raising=False)
    run = Skein(project).run("flows/pages.skein", executor="local")
    assert run.status == "invalid"
    assert "P017" in run.explain() and "DEPLOY_KEY" in run.explain()


@pytest.mark.parametrize("given", [{"stdin": "\ud800"}, {"args": ["\ud800"]}])
def test_a_text_that_no_command_can_get(tmp_path: Path, tool: str, given: dict[str, Any]) -> None:
    mark = tmp_path / "mark"
    args = [f"open({str(mark)!r}, 'w')", *given.get("args", [])]
    with pytest.raises(DriverError) as error:
        make(tmp_path, tool).run(tool, args, stdin=given.get("stdin"))
    assert error.value.kind == "invalid_request"
    assert not mark.exists()
