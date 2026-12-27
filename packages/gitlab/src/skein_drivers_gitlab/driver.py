"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar

from skein import setting

from skein_drivers_gitlab.generated import GitLab
from skein_drivers_openapi import (
    LinkPaging,
    OpenApiConfig,
    OpenApiDriver,
    Paging,
    ScriptedOpenApi,
)

VERSION = "0.1.1"
V4 = "/api/v4"


@dataclass(frozen=True)
class Keyset:
    """The orders in which a list has keyset pages. `usual` is the order it has when the caller
    names none, if that is one of them: another order would change what the caller gets."""

    orders: tuple[str, ...]
    usual: str = ""
    sort: str = "desc"


BY_ID = Keyset(("id",), usual="id")
# The lists for which GitLab documents keyset pages without a parameter for it in its description
# (docs.gitlab.com/api/rest, "Supported resources"). Not here: `/groups`, which has them only for
# a request without a token.
KEYSET = {
    f"{V4}/audit_events": BY_ID,
    f"{V4}/groups/{{id}}/audit_events": BY_ID,
    f"{V4}/projects/{{id}}/audit_events": BY_ID,
    f"{V4}/projects/{{id}}/jobs": BY_ID,
    f"{V4}/projects/{{id}}/packages/{{package_id}}/pipelines": BY_ID,
    f"{V4}/runners/{{id}}/jobs": BY_ID,
    f"{V4}/projects": Keyset(("id",)),
    f"{V4}/groups/{{id}}/projects": Keyset(("id",)),
    f"{V4}/users": Keyset(("id", "name", "username", "created_at", "updated_at"), usual="id"),
    f"{V4}/projects/{{id}}/registry/repositories/{{repository_id}}/tags": Keyset(
        ("name", "published_at"), usual="name", sort="asc"
    ),
    f"{V4}/projects/{{id}}/issues": Keyset(
        ("created_at", "updated_at", "title", "id", "weight", "due_date", "relative_position"),
        usual="created_at",
    ),
}


class GitLabConfig(OpenApiConfig):
    """The settings: those of every generated driver."""

    base_url: str = setting(
        GitLab.server, doc="The address of the instance, without /api/v4: https://gitlab.com."
    )
    auth: str = setting(
        "bearer", doc="bearer, header:PRIVATE-TOKEN, header:JOB-TOKEN (in a CI job) or none."
    )
    user_agent: str = setting(
        f"skein-drivers-gitlab/{VERSION}", doc="The name GitLab sees in User-Agent."
    )


class GitLabApi(GitLab, OpenApiDriver):
    """Calls GitLab."""

    class Config(GitLabConfig):
        pass

    config: Config
    # Both kinds of pages, keyset and numbers, have the address of the next one in this header.
    paging: ClassVar[Paging | None] = LinkPaging()

    def _first_page(
        self, paging: Paging, name: str, known: set[str], sent: Mapping[str, str]
    ) -> list[tuple[str, str]]:
        """Keyset pages where GitLab has them: they stay right while the list changes, and a
        long list has no last page."""
        if "pagination" in known:
            return [] if "pagination" in sent else [("pagination", "keyset")]
        keyset = KEYSET.get(self.operations[name]["path"])
        order = sent.get("order_by") or (keyset.usual if keyset else "")
        if keyset is None or order not in keyset.orders:
            return []
        asked = {"pagination": "keyset", "order_by": order, "sort": keyset.sort}
        return [(key, value) for key, value in asked.items() if key not in sent]


class ScriptedGitLab(GitLab, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
