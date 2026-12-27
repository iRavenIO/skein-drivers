"""The source plugin for `s3://`: how the core sees that an object changed, without reading it
(core docs/19 · Remote storage)."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from skein_drivers_s3.client import make_client
from skein_drivers_s3.objects import S3Object


class S3Source:
    """Asks the store about an object: is it there, and which content does it have."""

    scheme = "s3"

    def exists(self, uri: str, settings: Mapping[str, Any]) -> bool:
        return S3Object(make_client(settings), uri).is_file()

    def fingerprint(self, uri: str, settings: Mapping[str, Any]) -> str:
        """The version id when the bucket keeps versions, else the ETag."""
        head = S3Object(make_client(settings), uri).head()
        return head.version or head.etag
