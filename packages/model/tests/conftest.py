from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_model import LocalModel


@pytest.fixture
def local_model(tmp_path: Path) -> LocalModel:
    """A driver with its services set, as the core sets them before a capability runs."""
    return driver_for_test(LocalModel, root=tmp_path, settings={"prefix": "> "})
