"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import base64
import json
from collections.abc import Mapping
from typing import Any, ClassVar

import httpx2 as httpx
from skein import setting

from skein_drivers_bitbucket.generated import Bitbucket
from skein_drivers_openapi import (
    NextPaging,
    OpenApiConfig,
    OpenApiDriver,
    PagePaging,
    Paging,
    ScriptedOpenApi,
)
from skein_drivers_openapi.values import Pairs, pairs

VERSION = "0.1.0"
SIZE = "pagelen"
SOURCE = "get_repositories_src_by_path"  # a file, or with `/` at the end a directory
# The content of a file. What stands in it is never read as a page.
FILES = {
    "get_repositories_downloads_by_filename",
    "get_snippets_by_workspace_by_encoded_id_files_by_path",
    "get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path",
    "get_repositories_pipelines_steps_log",
    "get_repositories_pipelines_steps_logs_by_log_uuid",
}
# Pages with a number: the answer has no `next`.
NUMBERED = {"get_repositories_merge_queues", "get_repositories_merge_queues_queue"}
# Answers that may hold a secret, by a part of the name or the path.
HOLDS_SECRETS = ("hooks", "runners", "steps", "key_pair", "key-pair")
SECRETS = {"secret", "password", "private_key"}


class BitbucketApi(Bitbucket, OpenApiDriver):
    """Calls Bitbucket Cloud."""

    class Config(OpenApiConfig):
        base_url: str = setting(Bitbucket.server, doc="The address of the API of Bitbucket Cloud.")
        email: str = setting("", doc="The account of an API token. Needed with auth basic.")
        auth: str = setting(
            "bearer",
            doc="bearer (an access token of a repository, project or workspace, or an OAuth "
            "token), basic (email and API token) or none.",
        )
        user_agent: str = setting(
            f"skein-drivers-bitbucket/{VERSION}", doc="The name Bitbucket sees in User-Agent."
        )

        def _check_auth(self) -> None:
            super()._check_auth()
            if self.auth == "basic" and not self.email:
                raise ValueError("auth basic needs an email: the account the API token belongs to")

    config: Config
    # The next page is an address in the field `next`. 50 is what every list takes.
    paging: ClassVar[Paging | None] = NextPaging(
        answer="next", size_param=SIZE, max_size=50, items="values"
    )
    slashed: ClassVar[frozenset[str]] = frozenset({"path"})  # a file in a repository

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        # A property holds what an app stored, so it is no page either.
        if name in FILES or name.endswith("_properties_by_property_name"):
            return None
        if name == SOURCE and not str(given["path"]).endswith("/"):
            return None
        if name in NUMBERED:
            return PagePaging(size_param=SIZE, max_size=50, items="values")
        return self.paging

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        if name == SOURCE:
            return not (str(given["path"]).endswith("/") or given["format"])
        return name in FILES

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        found = super()._answer(name, given)
        where = str(given.get("path", "")) if name.startswith("api_") else name
        if any(part in where for part in HOLDS_SECRETS):
            self._hide(found)
        if name == SOURCE and self._cut_listing(found, str(given["path"])):
            self._more(f"{given['path']} is a directory with more entries: ask with `/` at the end")
        return found

    def _cut_listing(self, found: Any, path: str) -> bool:
        """Whether the text of a path without `/` is surely one page of a directory: every
        entry is a file or a directory below that path, and there is a next page."""
        if not isinstance(found, str) or path.endswith("/"):
            return False
        try:
            data = json.loads(found)
        except ValueError:
            return False
        if not isinstance(data, dict) or not isinstance(data.get("next"), str):
            return False
        entries = data.get("values")
        return (
            bool(entries)
            and isinstance(entries, list)
            and all(
                isinstance(entry, dict)
                and entry.get("type") in ("commit_file", "commit_directory")
                and str(entry.get("path", "")).startswith(f"{path}/")
                for entry in entries
            )
        )

    def _hide(self, data: Any) -> None:
        """Every secret of an answer goes to `self.secret`, so no record shows it."""
        if isinstance(data, dict):
            for key, value in data.items():
                if key in SECRETS and isinstance(value, str) and value:
                    self.secret(value)
                self._hide(value)
        elif isinstance(data, list):
            for value in data:
                self._hide(value)

    def _first_page(
        self, paging: Paging, name: str, known: set[str], sent: Mapping[str, str]
    ) -> Pairs:
        """The description leaves `pagelen` out of its lists, so it is added here."""
        size = paging.size(self.config.page_size)
        first: Pairs = [(SIZE, str(size))] if size and SIZE not in sent else []
        return first + pairs(paging.start())

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        found = super()._auth(url)  # it refuses a token that no header may have
        if self.config.auth == "basic":
            pair = f"{self.config.email}:{self.config.token}"
            self.secret(pair)  # in base64 nobody finds the token alone
            found = {"Authorization": f"Basic {base64.b64encode(pair.encode()).decode()}"}
        return found


class ScriptedBitbucket(Bitbucket, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
