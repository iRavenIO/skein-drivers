"""`--prefix`: paths of the description that stand behind a part of the address. A raw call names
the whole path, so what is not safe to repeat is refused with that part in front."""

from pathlib import Path
from typing import Any

import pytest
from pets import Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test
from test_generate import DESCRIPTIONS, generate, load

from skein_drivers_openapi import OpenApiDriver, ScriptedOpenApi

JOBS = DESCRIPTIONS / "jobs.yaml"
MORE = ("--prefix", "/wiki/v2", "--unsafe", "resubmitJob")


def contract(folder: Path, *more: str) -> type:
    found: type = load(generate(JOBS, folder, *more, name="jobs")).Jobs
    return found


def real(base: type) -> type:
    return type("JobsApi", (base, OpenApiDriver), {"__module__": base.__module__})


@pytest.mark.parametrize("left_out", [(), ("--skip", "resubmitJob")])
def test_the_prefix_is_sent_and_the_marked_path_is_refused(
    tmp_path: Path, left_out: tuple[str, ...]
) -> None:
    found = contract(tmp_path, *MORE, *left_out)
    with service(lambda asked: Reply(200, "{}")) as web:
        jobs: Any = driver_for_test(real(found), tmp_path, {"base_url": web.url, "auth": "none"})
        with pytest.raises(DriverError) as error:
            jobs.api_put("/wiki/v2/api/a/jobs/b/resubmit")
        assert error.value.data == {"sent": False} and web.asked == []
        jobs.put_job("a", "b")
    assert [asked.path for asked in web.asked] == ["/wiki/v2/api/a/jobs/b"]


def test_the_fake_refuses_it_too(tmp_path: Path) -> None:
    base = contract(tmp_path, *MORE)
    fake = type("Fake", (base, ScriptedOpenApi), {"__module__": base.__module__})(empty=True)
    with pytest.raises(DriverError):
        fake.precheck("api_put", {"path": "/wiki/v2/api/a/jobs/b/resubmit"})


def test_the_prefix_is_stored(tmp_path: Path) -> None:
    contract(tmp_path, *MORE)
    assert "prefix: /wiki/v2\n" in (tmp_path / "vendor" / "VERSION").read_text()
    generate(tmp_path / "vendor" / "jobs.yaml", tmp_path, name="jobs")
    text = (tmp_path / "src" / "skein_drivers_jobs" / "generated.py").read_text()
    assert "path_prefix: ClassVar[str] = '/wiki/v2'" in text.replace('"', "'")
