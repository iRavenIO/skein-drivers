"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import re
import time
from typing import ClassVar

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_github.app import Installation, installation, signed
from skein_drivers_github.generated import GitHub
from skein_drivers_openapi import (
    LinkPaging,
    OpenApiConfig,
    OpenApiDriver,
    Paging,
    ScriptedOpenApi,
)

VERSION = "0.1.1"
ENTERPRISE = "/api/v3"  # how the address of an Enterprise Server ends
SECONDARY_WAIT = 60.0  # what GitHub asks for when it names no time
# What only the app itself may ask, not one of its installations.
FOR_THE_APP = re.compile(
    r"/app(/.*)?|/marketplace_listing/.*|/(orgs|users)/[^/]+/installation"
    r"|/repos/[^/]+/[^/]+/installation"
)


def for_the_app(path: str) -> bool:
    """Whether a path below `base_url` takes the token that the app signs."""
    return FOR_THE_APP.fullmatch(path) is not None


class GitHubConfig(OpenApiConfig):
    """The settings: a token, or the three of a GitHub App."""

    base_url: str = setting(
        GitHub.server, doc="The address of the API. Enterprise Server: https://<host>/api/v3."
    )
    auth: str = setting("bearer", doc="bearer (a token), app (a GitHub App), basic or none.")
    app_id: str = setting("", doc="The client id of the app, or its app id, as a text.")
    installation_id: int = setting(0, doc="The installation the app works for.")
    private_key: str | None = setting(
        None, secret=True, doc="The private key of the app: the text of its PEM file."
    )
    api_version: str = setting(
        "2026-03-10", doc="The version of the API to ask for. Empty: the one GitHub chooses."
    )
    user_agent: str = setting(
        f"skein-drivers-github/{VERSION}", doc="The name GitHub sees in User-Agent."
    )

    def _check_auth(self) -> None:
        if self.auth != "app":
            super()._check_auth()
        elif not (self.app_id and self.installation_id and self.private_key):
            raise ValueError(
                "auth app needs app_id, installation_id and private_key, "
                "whose variable is in the environment"
            )


class GitHubApi(GitHub, OpenApiDriver):
    """Calls GitHub."""

    class Config(GitHubConfig):
        pass

    config: Config
    paging: ClassVar[Paging | None] = LinkPaging()
    headers: ClassVar[dict[str, str]] = {"Accept": "application/vnd.github+json"}
    _installation: Installation | None = None

    def _headers(self) -> dict[str, str]:
        version = self.config.api_version
        return self.headers | ({"X-GitHub-Api-Version": version} if version else {})

    def _graphql_address(self) -> str:
        base = self._base()
        if base.endswith(ENTERPRISE):
            return f"{base.removesuffix(ENTERPRISE)}/api/graphql"
        return super()._graphql_address()

    def _refused(self, response: httpx.Response, shown: str) -> DriverError:
        """The secondary limit is a 403 or a 429, and its headers may not say so."""
        error = super()._refused(response, shown)
        limited = response.status_code in (403, 429) and "secondary rate limit" in str(error)
        if limited and error.retry_after_s is None:
            return DriverError(
                str(error), kind="rate_limit", data=error.data, retry_after_s=SECONDARY_WAIT
            )
        return error

    # ---- a GitHub App ---------------------------------------------------------------------

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        if self.config.auth != "app":
            return super()._auth(url)
        base = httpx.URL(self._base()).raw_path.decode().rstrip("/")
        path = url.raw_path.decode().partition("?")[0]
        if for_the_app(path.removeprefix(base)):
            token = signed(self.config.app_id, self.config.private_key or "", time.time())
            self.secret(token)
        else:
            token = self._installation_token()
        return {"Authorization": f"Bearer {token}"}

    def _installation_token(self) -> str:
        """The token of the installation; a new one when there is none or it ends soon."""
        if self._installation is None or not self._installation.good(time.time()):
            number = self.config.installation_id
            url = self._address("", f"/app/installations/{number}/access_tokens")
            try:
                with self._client() as client:
                    answer = self._data(self._send(client, "POST", url, []))
            except DriverError as error:
                # A 404 here is about the app, not about what the step asked for.
                refused = error.kind in ("not_found", "invalid_request")
                raise DriverError(
                    f"no token for the installation {number}: {error}",
                    kind="auth" if refused else error.kind,
                    data={**(error.data or {}), "sent": False},
                    retry_after_s=error.retry_after_s,
                ) from None
            self._installation = installation(answer)
            self.secret(self._installation.token)
        return self._installation.token


class ScriptedGitHub(GitHub, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
