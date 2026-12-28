"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_argo_cd.generated import ArgoCd
from skein_drivers_openapi import (
    OpenApiConfig,
    OpenApiDriver,
    ScriptedOpenApi,
)
from skein_drivers_openapi.errors import unsent
from skein_drivers_openapi.methods import RAW, fits, forms

# Their answer never ends.
# The paths whose answer is a log: a workflow or an application may be called so too.
LOGS = (
    "/api/v1/applications/{name}/logs",
    "/api/v1/applications/{name}/pods/{podName}/logs",
)
# Events are what others wrote; a repository or a cluster may be called `events` too.
EVENTS = "/api/v1/projects/{name}/events"
ENDLESS = ("/api/v1/stream/",)
# What an answer may hold that nobody should read; `keyData` only of a connection to a cluster,
# because a GPG key has a public one.
SECRETS = (
    "token",
    "bearerToken",
    "password",
    "sshPrivateKey",
    "tlsClientCertKey",
    "githubAppPrivateKey",
    "azureServicePrincipalClientSecret",
    "clientSecret",
    "gcpServiceAccountKey",
)
# The answers that hold what the server keeps or makes. Applications, logs, events and manifests
# hold what others wrote.
HOLDERS = tuple(
    f"/api/v1/{name}"
    for name in (
        "account",
        "clusters",
        "projects",
        "repocreds",
        "repositories",
        "session",
        "write-repocreds",
        "write-repositories",
    )
)


class ArgoCdApi(ArgoCd, OpenApiDriver):
    """Calls an Argo CD server."""

    class Config(OpenApiConfig):
        base_url: str = setting(doc="The address of Argo CD, such as https://argocd.example.com.")

    config: Config

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        self._refuse_endless(capability, params)
        super().precheck(capability, params)

    def _refuse_endless(self, name: str, given: Mapping[str, Any]) -> None:
        sent = given.get("params") if name in RAW else None
        followed = [given.get("follow")]
        if isinstance(sent, Mapping):
            followed.append(sent.get("follow"))
        if any(value not in (None, False, "", "false") for value in followed):
            raise unsent("a log that is followed does not end: leave follow out")
        if name in RAW:
            for form in forms(str(given.get("path", ""))):
                if f"{form.lower()}/".startswith(ENDLESS):
                    raise unsent(f"the answer of {form} never ends")

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        self._refuse_endless(name, given)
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
        # The server answers 415 to a change that does not say it is JSON, also without a body.
        if method != "GET":
            headers = {**(headers or {}), "Content-Type": "application/json"}
        return super()._send(client, method, url, query, headers, body, media, unsafe)

    def _check_answer(self, response: httpx.Response, head: bytes, asked: httpx.URL) -> None:
        # The API never answers with a page: it is the sign-in of a proxy in front of it.
        if response.headers.get("content-type", "").lower().startswith("text/html"):
            shown = f"{response.request.method} {self._shown(response.request.url)}"
            text = f"{shown}: a web page came back, not the API: sign in failed"
            raise DriverError(text, kind="auth", data={"status": response.status_code})

    def _below(self, response: httpx.Response) -> str:
        """The path of a request without that of `base_url`."""
        prefix = httpx.URL(self._base()).path.rstrip("/")
        return response.request.url.path.removeprefix(prefix)

    def _data(self, response: httpx.Response) -> Any:
        path = self._below(response)
        if response.content and any(fits(template, path) for template in LOGS):
            return self._lines(response)
        data = super()._data(response)
        if isinstance(data, dict) and "metadata" in data and data.get("items", []) is None:
            data["items"] = []  # how Kubernetes writes an empty list
        return data

    def _secret_names(self, response: httpx.Response) -> set[str]:
        """The secrets of the answers that hold them, a new token among them."""
        path = f"{self._below(response)}/"
        if path.startswith(tuple(f"{one}/" for one in HOLDERS)) and not fits(EVENTS, path):
            return {*SECRETS, "tlsClientConfig.keyData"}
        return set()

    def _lines(self, response: httpx.Response) -> list[Any]:
        """A log: one JSON object for each line, with the line in `result` or an `error`."""
        shown = self._shown(response.request.url)
        found: list[Any] = []
        for line in response.text.split("\n"):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                if "error" in row:
                    told = str(row["error"].get("message", "the log failed"))
                    said = self._clean(f"{shown}: ", told)
                    raise DriverError(said, kind="unavailable")
                found.append(row["result"])
            except (ValueError, KeyError, TypeError, AttributeError):
                text = f"{shown}: a line of the log is not what the API writes"
                raise DriverError(text, kind="unavailable") from None
        return found


class ScriptedArgoCd(ArgoCd, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
