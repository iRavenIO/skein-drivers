"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import base64
import re
from collections.abc import Mapping
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_azure_devops.generated import AzureDevops
from skein_drivers_openapi import (
    CursorPaging,
    OffsetPaging,
    OpenApiConfig,
    OpenApiDriver,
    Page,
    Paging,
    ScriptedOpenApi,
)
from skein_drivers_openapi.errors import unsent

# The content of a file or an attachment is never read as a page of a list.
CONTENT = ("items_", "blobs_", "attachments_", "pull_request_attachments_")
# These operations are a preview: their `api-version` says it.
PREVIEWS = {
    "comments_reactions_": 1,
    "comments_versions_": 1,
    "comment_reactions_": 1,
    "comments_": 4,
}
# The pairs of parameters that skip and take entries, and the parameters that take.
SKIPS = (("$skip", "$top"), ("skip", "top"), ("searchCriteria.$skip", "searchCriteria.$top"))
TOPS = tuple(top for _, top in SKIPS)
# What an answer, or an entry of its list, says when it does not hold everything.
CUT = ("hasMore", "hasMoreCommits", "commentTruncated")
REPORTING = ("reporting_work_item_", "work_item_revisions_discussions_")
# The preview number of the operation that runs; each thread has its own.
PREVIEW: ContextVar[int] = ContextVar("skein_drivers_azure_devops_preview", default=0)


@dataclass(frozen=True, kw_only=True)
class TokenPaging(Paging):
    """The header `x-ms-continuationtoken` of an answer goes back in `continuationToken`."""

    param: str = "continuationToken"
    size_param: str = "$top"

    def after(self, page: Page) -> str | dict[str, Any] | None:
        token = page.headers.get("x-ms-continuationtoken")
        return {self.param: token} if token else None


class AzureDevopsApi(AzureDevops, OpenApiDriver):
    """Calls Azure DevOps."""

    # A change too is sent to the page to sign in when the token is not taken.
    login_paths = ("/_signin",)

    class Config(OpenApiConfig):
        base_url: str = setting(AzureDevops.server, doc="The address of Azure DevOps.")
        auth: str = setting(
            "basic", doc="basic: a personal access token. bearer: a token of Microsoft Entra."
        )
        api_version: str = setting("7.1", doc="The version of the API, sent as api-version.")

        def __post_init__(self) -> None:
            super().__post_init__()
            if not re.fullmatch(r"\d+\.\d+", self.api_version):
                raise ValueError("api_version is a version of Azure DevOps, such as 7.1")

    config: Config

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        if self.config.auth != "basic":
            return super()._auth(url)
        token = self.config.token or ""
        if not (token.isascii() and token.isprintable()):
            text = "the token holds a character no header may have, such as a line break"
            raise unsent(text, "auth")
        # A personal access token is the password of an empty name.
        pair = base64.b64encode(f":{token}".encode()).decode()
        self.secret(f":{token}")
        self.secret(pair)
        return {"Authorization": f"Basic {pair}"}

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        PREVIEW.set(next((n for start, n in PREVIEWS.items() if name.startswith(start)), 0))
        return super()._answer(name, given)

    def _send(
        self,
        client: httpx.Client,
        method: str,
        url: str,
        query: list[tuple[str, str]],
        headers: Mapping[str, str] | None = None,
        body: Any = None,
        media: str = "",
        unsafe: bool = False,
    ) -> httpx.Response:
        if "api-version" not in (name for name, _ in query):
            number = PREVIEW.get()
            preview = f"-preview.{number}" if number else ""
            query = [*query, ("api-version", f"{self.config.api_version}{preview}")]
        return super()._send(client, method, url, query, headers, body, media, unsafe)

    def _check_answer(self, response: httpx.Response, head: bytes, asked: httpx.URL) -> None:
        # A token that is not valid gets status 203 or a redirect, and then a page to sign in.
        method = response.request.method
        kind = response.headers.get("content-type", "").lower()
        moved = response.request.url.path != asked.path
        if response.status_code == 203 or (
            kind.startswith("text/html") and (moved or method != "GET")
        ):
            shown = f"{method} {self._shown(response.request.url)}"
            text = f"{shown}: a page to sign in came back: the token is not taken"
            raise DriverError(text, kind="auth", data={"status": response.status_code})

    def _data(self, response: httpx.Response) -> Any:
        data = super()._data(response)
        if isinstance(data, dict):
            listed = data.get("value")
            for entry in [data, *(listed if isinstance(listed, list) else [])]:
                if isinstance(entry, dict) and any(entry.get(name) is True for name in CUT):
                    shown = self._shown(response.request.url)
                    self._more(f"{shown}: the answer says that there is more: it is cut")
                    break
        return data

    def _secret_names(self, response: httpx.Response) -> set[str]:
        """An address that gives an artifact or a log without a token is a secret."""
        return {"signedContent.url"}

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        operation = self.operations[name]
        if name.startswith(CONTENT) or name == "pull_requests_get_pull_request":
            return None
        known = {place.partition(" ")[2] for place in operation.get("params", {}).values()}
        # Who says how many entries to give gets no more than those.
        places = operation.get("params", {}).items()
        if any(given.get(one) is not None for one, at in places if at.partition(" ")[2] in TOPS):
            return None
        if name.startswith(REPORTING):
            return CursorPaging(
                answer="continuationToken",
                param="continuationToken",
                size_param="$top",
                last="isLastBatch",
                items="values",
            )
        if name.startswith("comments_get_comments") and "continuationToken" in known:
            return CursorPaging(
                answer="continuationToken",
                param="continuationToken",
                size_param="$top",
                items="comments",
            )
        if name == "pull_request_iteration_changes_get":
            return CursorPaging(
                answer="nextSkip", param="$skip", size_param="$top", items="changeEntries"
            )
        if name == "diffs_get":
            return OffsetPaging(
                param="$skip", size_param="$top", last="allChangesIncluded", items="changes"
            )
        if name == "commits_get_changes":
            return OffsetPaging(param="skip", size_param="top", items="changes")
        for skip, top in SKIPS:
            if {skip, top} <= known:
                return OffsetPaging(param=skip, size_param=top)
        if "continuationToken" in known:
            return TokenPaging()
        # A size without a way to the next page would cut the list without a word.
        return None if known.intersection(TOPS) else TokenPaging(size_param="")

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        return bool(given.get("download")) or given.get("format") == "octetStream"


class ScriptedAzureDevops(AzureDevops, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
