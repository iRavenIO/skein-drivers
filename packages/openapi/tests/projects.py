"""A project with one flow, to see what a run keeps of a driver. The tests of the generated drivers
use it too."""

from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

from skein.api import Run, Skein

STEP = '''from skein import Result, when


@when("the service is asked", drivers={{{name!r}: [{capability!r}]}}, outputs={{"said": object}})
def ask(ctx):
    """Give what the service says."""
    return Result(0, outputs={{"said": ctx.drivers.{name}.{call}}})
'''
FLOW = "FLOW: Ask\n\n  SCENARIO: Main\n    WHEN the service is asked\n      AS [answer]\n"


def ask(root: Path, use: str, settings: dict[str, Any], call: str) -> Run:
    """The run of a step that gives what `call` gives, for example `api_get("/x")`. The secrets
    of the driver are in the environment."""
    name = "service"
    files = {
        "skein.toml": '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        f'[drivers.{name}]\nuse = "{use}"\n',
        f"config/drivers/{name}.yaml": json.dumps(settings),  # JSON is YAML too
        "steps/asks.py": STEP.format(name=name, capability=call.partition("(")[0], call=call),
        "flows/ask.skein": FLOW,
    }
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text)
    return Skein(root).run("flows/ask.skein", executor="local")


def holding(run: Run, secret: str) -> list[str]:
    """The files of the run that hold the secret, as it is or in base64."""
    assert run.dir is not None
    raw = secret.encode()
    forms = (raw, base64.b64encode(raw))
    files = [path for path in run.dir.rglob("*") if path.is_file()]
    assert files
    return [str(path) for path in files if any(form in path.read_bytes() for form in forms)]
