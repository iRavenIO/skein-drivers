"""Read public images as nobody (`live`). Nothing is changed."""

from __future__ import annotations

from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_oci import OciApi

pytestmark = pytest.mark.live


@pytest.mark.parametrize(
    ("url", "repository", "tag"),
    [
        ("https://registry-1.docker.io", "library/alpine", "latest"),
        ("https://ghcr.io", "astral-sh/uv", "latest"),
    ],
)
def test_a_public_image(tmp_path: Path, url: str, repository: str, tag: str) -> None:
    api = driver_for_test(OciApi, root=tmp_path, settings={"base_url": url, "auth": "none"})
    assert api.digest(repository, tag)["digest"].startswith("sha256:")
    assert api.image_config(repository, tag)["os"] == "linux"
    assert api.tags(repository)["tags"]
