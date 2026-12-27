"""A model per step: two bindings of one class, one of them chosen on a line (T12.6)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest
from skein import Skein

PROJECT = Path(__file__).parent / "project"
RECORDED = '''"""A model that writes down which model was asked, instead of asking it."""

import json
from pathlib import Path

from skein import Settings, setting

from skein_drivers_model import Completion, Model


class Recorded(Model):
    class Config(Settings):
        api_key: str = setting(secret=True)
        model: str = setting()

    def complete(self, prompt, **options):
        raise NotImplementedError

    def structured(self, prompt, schema, **options):
        with (Path(__file__).parent / "asked.jsonl").open("a") as file:
            file.write(json.dumps([self.config.model, self.config.api_key]) + "\\n")
        return Completion("", {"label": "bug"}, self.config.model, 1, 1, "stop")

    def embed(self, texts):
        raise NotImplementedError
'''
FEATURE = """FLOW: Two models

  SCENARIO: Main
    THEN classify the text {input.text}
      AS [cheap]
    THEN classify the text {input.text}
      WITH the strong model [model_smart]
      AS [smart]
"""


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns("__pycache__", ".runs"))
    (root / "drivers").mkdir()
    (root / "drivers" / "recorded.py").write_text(RECORDED)
    (root / "flows" / "two.skein").write_text(FEATURE)
    (root / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n[use]\nsteps = ["steps/"]\n'
        '[drivers.model]\nuse = "drivers.recorded:Recorded"\n'
        '[drivers.model_smart]\nextends = "model"\n'
    )
    settings = root / "config" / "drivers"
    settings.mkdir(parents=True)
    (settings / "model.yaml").write_text("model: cheap-1\n")
    (settings / "model_smart.yaml").write_text("model: strong-1\n")
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL__API_KEY", "one-key")
    return root


def asked(root: Path) -> list[list[str]]:
    file = root / "drivers" / "asked.jsonl"
    return [json.loads(line) for line in file.read_text().splitlines()]


def test_a_line_chooses_its_model_and_the_key_is_set_once(project: Path) -> None:
    run = Skein(project).run("flows/two.skein", {"text": "it breaks"}, executor="inline")
    assert run.status == "passed", run.explain()
    assert asked(project) == [["cheap-1", "one-key"], ["strong-1", "one-key"]]


def test_the_environment_names_the_model_too(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (project / "config" / "drivers" / "model_smart.yaml").unlink()
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL_SMART__MODEL", "strong-2")
    run = Skein(project).run("flows/two.skein", {"text": "it breaks"}, executor="inline")
    assert run.status == "passed", run.explain()
    assert [model for model, _ in asked(project)] == ["cheap-1", "strong-2"]
