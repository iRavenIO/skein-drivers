from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_example import LocalExample


@pytest.fixture
def local_example(tmp_path: Path) -> LocalExample:
    """A driver with its services set, as the core sets them before a capability runs."""
    return driver_for_test(LocalExample, root=tmp_path, settings={"prefix": "> "})
