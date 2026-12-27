"""`--unsafe`: an operation that its method calls safe to repeat, and that is not."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test
from test_generate import DESCRIPTIONS, generate, load

from skein_drivers_openapi import OpenApiDriver, ScriptedOpenApi, flags
from skein_drivers_openapi.generate import main
from skein_drivers_openapi.testing import openapi_contract

JOBS = DESCRIPTIONS / "jobs.yaml"
UNSAFE = ("--unsafe", "resubmitJob", "--unsafe", "exec_*")
PUT, EXEC = "/api/a/jobs/b/resubmit", "/api/a/pods/b/exec"


def contract(folder: Path, *more: str) -> type:
    found: type = load(generate(JOBS, folder, *more, name="jobs")).Jobs
    return found


def real(folder: Path, *more: str) -> type:
    base = contract(folder, *more)
    return type("JobsApi", (base, OpenApiDriver), {"__module__": base.__module__})


def start(folder: Path, url: str, *more: str) -> Any:
    settings = {"base_url": url, "auth": "none"}
    return driver_for_test(real(folder, *UNSAFE, *more), folder, settings)


def test_the_flag_is_taken_away_and_the_docstring_says_so(tmp_path: Path) -> None:
    found: Any = contract(tmp_path, *UNSAFE)
    assert flags(found) == flags(found) | {
        "get_job": "read_only",
        "put_job": "idempotent",
        "resubmit_job": "",
        "exec_pod": "",
        "api_get": "read_only",
        "api_put": "idempotent",
    }
    assert "Not safe to repeat" in (found.resubmit_job.__doc__ or "")
    assert "Not safe to repeat" in (found.exec_pod.__doc__ or "")
    assert "Not safe to repeat" not in (found.put_job.__doc__ or "")


def test_the_choice_is_stored_and_the_bytes_stay(tmp_path: Path) -> None:
    path = generate(JOBS, tmp_path, *UNSAFE, name="jobs")
    first = path.read_bytes()
    stored = (tmp_path / "vendor" / "VERSION").read_text()
    assert "unsafe: resubmitJob\nunsafe: exec_*\n" in stored
    generate(tmp_path / "vendor" / "jobs.yaml", tmp_path, name="jobs")
    assert path.read_bytes() == first
    assert (tmp_path / "vendor" / "VERSION").read_text() == stored


def test_without_the_option_nothing_is_added(tmp_path: Path) -> None:
    text = generate(JOBS, tmp_path, name="jobs").read_text()
    assert "unsafe" not in text and "left_out" not in text


@pytest.mark.parametrize("pattern", ["addJob", "add_job", "nothing*", "*"])
def test_a_flag_that_is_not_there_cannot_be_taken(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], pattern: str
) -> None:
    command = [str(JOBS), "--package", str(tmp_path), "--name", "jobs", "--unsafe", pattern]
    assert main(command) == 1
    assert pattern in "".join(capsys.readouterr())
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize(
    ("capability", "path"),
    [
        ("api_put", PUT),
        ("api_put", "/api/other/jobs/x.y-1/resubmit"),
        ("api_put", "/api/a/jobs/b/%72esubmit"),
        ("api_put", "/api/a/jobs/b/re%2573ubmit"),
        ("api_put", "/api/a/jobs/b%2Fresubmit"),
        ("api_put", "/api/a%2Fz/jobs/b/resubmit"),
        ("api_put", "/api/a%2Fz/jobs/b/%72esubmit"),
        ("api_put", "/api/a/jobs/b/RESUBMIT"),
        ("api_put", PUT + "/"),
        ("api_put", PUT + "//"),
        ("api_put", "//api//a/jobs/b//resubmit"),
        ("api_put", PUT + ";v=1"),
        ("api_put", PUT + ".json"),
        ("api_put", "/api/a/jobs/b/-/resubmit"),
        ("api_get", EXEC),
        ("api_get", EXEC + "/"),
        ("api_head", EXEC),  # a server answers HEAD by running its GET
    ],
)
@pytest.mark.parametrize("left_out", [(), ("--skip", "resubmitJob", "--skip", "execPod")])
def test_the_raw_call_refuses_the_path(
    tmp_path: Path, capability: str, path: str, left_out: tuple[str, ...]
) -> None:
    with service(lambda asked: Reply(200, "{}")) as web:
        jobs = start(tmp_path, web.url, *left_out)
        with pytest.raises(DriverError) as error:
            getattr(jobs, capability)(path)
        assert not web.asked
    assert error.value.kind == "invalid_request"
    assert error.value.data == {"sent": False}
    name = "exec_pod" if "exec" in path else "resubmit_job"
    assert (name in str(error.value)) is (not left_out)


def test_the_raw_call_goes_to_every_other_path(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, "{}")) as web:
        jobs = start(tmp_path, web.url)
        jobs.api_put("/api/a/jobs/b")
        jobs.api_get(PUT)  # only the PUT of this path is marked
        jobs.api_post(PUT)  # no flag: the core does not repeat it
        assert [asked.method for asked in web.asked] == ["PUT", "GET", "POST"]


@pytest.mark.parametrize(
    ("capability", "times"), [("put_job", 3), ("resubmit_job", 1), ("exec_pod", 1)]
)
def test_after_a_lost_answer_it_is_not_sent_again(
    tmp_path: Path, capability: str, times: int
) -> None:
    def lost(asked: Asked) -> Reply:
        raise ConnectionAbortedError

    with service(lost) as web:
        jobs: Any = start(tmp_path, web.url)
        jobs.call_retries = 3
        with pytest.raises(DriverError) as error:
            getattr(jobs, capability)("a", "b")
        assert len(web.asked) == times
        assert "sent" not in error.value.data


def test_an_unsafe_operation_carries_the_once_key_and_reads_no_pages(tmp_path: Path) -> None:
    base = real(tmp_path, *UNSAFE)
    paged = type(
        "Paged",
        (base,),
        {"__module__": base.__module__, "idempotency_header": "Idempotency-Key"},
    )
    link = {"Content-Type": "application/json", "Link": '</api/a/pods/b/exec?page=2>; rel="next"'}
    with service(lambda asked: Reply(200, "[1]", headers=link)) as web:
        jobs: Any = driver_for_test(paged, tmp_path, {"base_url": web.url, "auth": "none"})
        jobs.once_key = "k"
        jobs.resubmit_job("a", "b")
        jobs.exec_pod("a", "b")
        jobs.put_job("a", "b")
    keys = [asked.headers.get("idempotency-key") for asked in web.asked]
    assert keys == ["k", "k-2", None]


class _Fake(ScriptedOpenApi):
    pass


def test_the_contract_suite_and_the_fake_follow_the_mark(tmp_path: Path) -> None:
    base = contract(tmp_path, *UNSAFE, "--skip", "resubmitJob")
    scripted = type("ScriptedJobs", (base, _Fake), {"__module__": base.__module__})
    fake: Any = scripted(empty=True)
    with pytest.raises(DriverError):
        fake.api_put(PUT)
    suite: Any = openapi_contract(scripted)
    suite().test_the_flags_follow_from_the_methods()
