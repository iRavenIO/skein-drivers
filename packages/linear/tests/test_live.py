"""Read-only calls to Linear. With SKEIN_LINEAR_TEST_TOKEN they ask for that workspace; without
it only what Linear says to a key that is not one."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_linear import LinearApi

pytestmark = pytest.mark.live
TOKEN = os.environ.get("SKEIN_LINEAR_TEST_TOKEN", "")


def make(root: Path, token: str) -> Any:
    environ = {"SKEIN_DRIVERS__LINEAR__TOKEN": token}
    return driver_for_test(LinearApi, root=root, environ=environ)


@pytest.mark.skipif(not TOKEN, reason="needs a workspace: set SKEIN_LINEAR_TEST_TOKEN")
def test_a_workspace(tmp_path: Path) -> None:
    linear = make(tmp_path, TOKEN)
    assert linear.graphql_read("{ viewer { id } }")["viewer"]["id"]
    assert isinstance(linear.issues(limit=2), list)


def test_a_key_that_is_not_one(tmp_path: Path) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path, "not-a-key").issues(limit=1)
    assert error.value.kind == "auth"
