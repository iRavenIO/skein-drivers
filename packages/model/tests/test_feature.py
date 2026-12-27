"""A flow that classifies a text with `structured`, on OpenAIModel with a mocked API (T4.4)."""

from __future__ import annotations

import json
import shutil
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein import Skein
from skein.testing import driver_for_test, fake, run_flow

from skein_drivers_model import Model
from skein_drivers_model.openai import OpenAIModel

PROJECT = Path(__file__).parent / "project"
KEY = "sk-feature-key-9876543210"
Handler = Callable[[httpx.Request], httpx.Response]


def answer(label: str) -> httpx.Response:
    content = json.dumps({"label": label})
    return httpx.Response(
        200,
        json={
            "id": "chatcmpl-feature",
            "object": "chat.completion",
            "created": 1700000000,
            "model": "gpt-test-2026-01-01",
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": content},
                    "finish_reason": "stop",
                }
            ],
            "usage": {"prompt_tokens": 40, "completion_tokens": 5, "total_tokens": 45},
        },
    )


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns("__pycache__", ".runs"))
    return root


def model_for(root: Path, handler: Handler) -> OpenAIModel:
    driver = driver_for_test(
        OpenAIModel,
        root=root,
        settings={"model": "gpt-test"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )
    client = openai.OpenAI(
        api_key=KEY,
        max_retries=0,
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    )
    driver._client = lambda: client  # type: ignore[method-assign]
    return driver


def run(root: Path, driver: Any, **options: Any) -> Any:
    return run_flow(
        root / "flows" / "classify.skein",
        {"text": "the invoice is wrong"},
        drivers={"model": driver},
        root=root,
        settings={"services.log.level": "debug"},
        **options,
    )


def files_text(run_dir: Path) -> str:
    return "\n".join(p.read_text(errors="replace") for p in run_dir.rglob("*") if p.is_file())


def test_feature_the_label_comes_from_the_model(project: Path) -> None:
    result = run(project, model_for(project, lambda request: answer("billing")))
    assert result.status == "passed", result.explain()
    assert result.outputs("classified") == {"label": "billing"}


def test_feature_the_core_counts_the_call_and_the_tokens(project: Path) -> None:
    result = run(project, model_for(project, lambda request: answer("bug")))
    assert result.context is not None
    assert result.context.metrics == {
        "driver_calls": 1,
        "input_tokens": 40,
        "output_tokens": 5,
    }


def test_feature_an_answer_outside_the_list_is_rejected_by_the_core(project: Path) -> None:
    result = run(project, model_for(project, lambda request: answer("spam")))
    assert result.status == "failed"
    assert "not one of bug, billing, other" in result.explain()
    assert result.failure is not None and result.failure.reason == "error"


def test_feature_a_429_then_a_200_is_retried_by_skein(project: Path) -> None:
    calls: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        if len(calls) == 1:
            return httpx.Response(429, json={"error": {"message": "slow down", "type": "x"}})
        return answer("bug")

    result = run(project, model_for(project, handler))
    assert result.status == "passed", result.explain()
    assert result.outputs("classified") == {"label": "bug"}
    assert len(calls) == 2
    assert result.dir is not None
    attempts = sorted(p.name for p in result.dir.glob("steps/*/attempt-*"))
    assert attempts == ["attempt-1", "attempt-2"]


BUSY_ONCE = '''"""OpenAIModel with an API that answers 429 to the first request of the project."""

import json
from pathlib import Path

import httpx2 as httpx
import openai

from skein_drivers_model.openai import OpenAIModel

SEEN = Path(__file__).parent / "requests"
ANSWER = ...


def handler(request):
    with SEEN.open("a") as seen:
        seen.write("x")
    if SEEN.stat().st_size == 1:
        body = {"error": {"message": "slow down", "type": "x"}}
        return httpx.Response(429, json=body, headers={"retry-after": "0"})
    return httpx.Response(200, json=ANSWER)


class BusyOnce(OpenAIModel):
    def _client(self):
        http = httpx.Client(transport=httpx.MockTransport(handler))
        return openai.OpenAI(api_key="k", max_retries=0, http_client=http)
'''


@pytest.mark.parametrize(("tries", "attempts"), [("3", 1), ("1", 2)])
def test_feature_a_call_is_repeated_inside_one_attempt(
    project: Path, monkeypatch: pytest.MonkeyPatch, tries: str, attempts: int
) -> None:
    (project / "drivers").mkdir()
    code = BUSY_ONCE.replace("...", repr(answer("bug").json()), 1)
    (project / "drivers" / "busy.py").write_text(code)
    toml = project / "skein.toml"
    use = "skein_drivers_model.openai:OpenAIModel"
    toml.write_text(toml.read_text().replace(use, "drivers.busy:BusyOnce", 1))
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL__API_KEY", KEY)
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL__MODEL", "gpt-test")
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL__CALL_RETRIES", tries)
    result = Skein(project).run(
        project / "flows" / "classify.skein", {"text": "the invoice is wrong"}
    )
    assert result.status == "passed", result.explain()
    assert result.dir is not None and result.context is not None
    assert (project / "drivers" / "requests").read_text() == "xx"
    assert len(list(result.dir.glob("steps/*/attempt-*"))) == attempts
    assert result.context.metrics.get("driver_retries", 0) == (1 if tries == "3" else 0)


def test_feature_the_key_is_nowhere_in_the_run_folder_or_the_run_log(project: Path) -> None:
    result = run(project, model_for(project, lambda request: answer("bug")))
    assert result.status == "passed", result.explain()
    assert result.dir is not None and result.log_file is not None
    assert KEY not in files_text(result.dir) and KEY not in result.log_file.read_text()
    failed = run(
        project,
        model_for(
            project,
            lambda request: httpx.Response(
                401, json={"error": {"message": f"bad key {KEY}", "type": "auth"}}
            ),
        ),
    )
    assert failed.status == "failed" and failed.dir is not None and failed.log_file is not None
    assert KEY not in files_text(failed.dir) and KEY not in failed.log_file.read_text()


def test_feature_the_driver_records_reach_the_run_log(project: Path) -> None:
    result = run(project, model_for(project, lambda request: answer("bug")))
    ours = [r for r in result.log if r.get("driver") == "model"]
    assert [r["fields"]["capability"] for r in ours] == ["structured"]
    assert ours[0]["fields"]["provider"] == "openai"


def test_feature_a_dry_run_does_not_call_the_model(project: Path) -> None:
    def never(request: httpx.Request) -> httpx.Response:
        raise AssertionError("a dry run must not call the model")

    result = run(project, model_for(project, never), dry_run=True)
    assert result.status == "passed", result.explain()
    assert result.outputs("classified") == {"label": "other"}


def test_feature_the_same_feature_runs_on_a_fake(project: Path) -> None:
    script = Path(__file__).parent.parent / "fixtures" / "model.yaml"
    result = run(project, fake(Model, from_yaml=script))
    assert result.status == "passed", result.explain()
    assert result.outputs("classified") == {"label": "bug"}
