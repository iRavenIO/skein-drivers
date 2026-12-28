"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_argo_workflows.generated import ArgoWorkflows
from skein_drivers_openapi import (
    CursorPaging,
    OpenApiConfig,
    OpenApiDriver,
    Paging,
    ScriptedOpenApi,
)
from skein_drivers_openapi.errors import unsent
from skein_drivers_openapi.methods import RAW, fits, forms

# Their answer never ends.
# The paths whose answer is a log: a workflow or an application may be called so too.
LOGS = (
    "/api/v1/workflows/{namespace}/{name}/log",
    "/api/v1/workflows/{namespace}/{name}/{podName}/log",
)
ENDLESS = ("/api/v1/stream/", "/api/v1/workflow-events/")
# The arguments, and the parameters of a raw call, that make a log go on while a workflow runs.
# The paths that give the content of an artifact, which may be a web page itself.
ARTIFACTS = ("/artifacts/", "/artifacts-by-uid/", "/artifact-files/", "/input-artifacts")
FOLLOW = ("log_options_follow", "pod_log_options_follow")
FOLLOW_PARAMS = ("logOptions.follow", "podLogOptions.follow")


class ArgoWorkflowsApi(ArgoWorkflows, OpenApiDriver):
    """Calls an Argo Workflows server."""

    class Config(OpenApiConfig):
        base_url: str = setting(doc="The address of the Argo server, such as https://argo:2746.")

    config: Config

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        self._refuse_endless(capability, params)
        super().precheck(capability, params)

    def _refuse_endless(self, name: str, given: Mapping[str, Any]) -> None:
        sent = given.get("params") if name in RAW else None
        followed = [given.get(argument) for argument in FOLLOW]
        if isinstance(sent, Mapping):
            followed += [sent.get(param) for param in FOLLOW_PARAMS]
        if any(value not in (None, False, "", "false") for value in followed):
            raise unsent("a log that is followed does not end: leave follow out")
        if name in RAW:
            for form in forms(str(given.get("path", ""))):
                if f"{form.lower()}/".startswith(ENDLESS):
                    raise unsent(f"the answer of {form} never ends")

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        self._refuse_endless(name, given)
        return super()._answer(name, given)

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        known = self.operations[name].get("params", {}).values()
        # The answer with the values of a label has no cursor: a size would cut it silently.
        if "query listOptions.continue" not in known or name.endswith("_label_values"):
            return None
        return CursorPaging(
            answer="metadata.continue",
            param="listOptions.continue",
            size_param="listOptions.limit",
            items="items",
        )

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        return name.startswith("artifact_service_")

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
        return super()._send(client, method, url, query, headers, body, media, unsafe)

    def _check_answer(self, response: httpx.Response, head: bytes, asked: httpx.URL) -> None:
        # The API never answers with a page: it is the sign-in of a proxy in front of it.
        html = response.headers.get("content-type", "").lower().startswith("text/html")
        if html and not self._below(response).startswith(ARTIFACTS):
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


class ScriptedArgoWorkflows(ArgoWorkflows, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
