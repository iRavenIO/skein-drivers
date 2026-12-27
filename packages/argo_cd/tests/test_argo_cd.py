"""The contract suite over the fake, and that `generated.py` is what the generator writes."""

import shutil
from pathlib import Path

from skein_drivers_argo_cd import ScriptedArgoCd
from skein_drivers_openapi.generate import main
from skein_drivers_openapi.testing import openapi_contract

PACKAGE = Path(__file__).parents[1]
GENERATED = Path("src", "skein_drivers_argo_cd", "generated.py")

# openapi_contract returns a test class; pytest collects it by its name.
TestArgoCd = openapi_contract(ScriptedArgoCd)


def test_nobody_changed_the_output_by_hand(tmp_path: Path) -> None:
    shutil.copytree(PACKAGE / "vendor", tmp_path / "vendor")
    version = (PACKAGE / "vendor" / "VERSION").read_text(encoding="utf-8")
    file = version.partition("file: ")[2].splitlines()[0]
    command = [str(tmp_path / "vendor" / file), "--package", str(tmp_path), "--name", "argo_cd"]
    assert main(command) == 0
    assert (tmp_path / GENERATED).read_bytes() == (PACKAGE / GENERATED).read_bytes()
    assert (tmp_path / "vendor" / "VERSION").read_text(encoding="utf-8") == version
