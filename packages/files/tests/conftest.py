from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_files import LocalFiles


@pytest.fixture
def local_files(tmp_path: Path) -> LocalFiles:
    """A driver with its services set, as the core sets them before a capability runs."""
    return driver_for_test(LocalFiles, root=tmp_path, settings={"prefix": "> "})
