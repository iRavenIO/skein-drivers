"""`JenkinsApi`: the remote access API of Jenkins on the runtime of `skein-drivers-openapi`, and
`ScriptedJenkins`, its fake (docs/jenkins.md)."""

from __future__ import annotations

import base64
import re
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_jenkins.contract import Jenkins, job_path, login_page
from skein_drivers_openapi import OpenApiDriver, RequestConfig, ScriptedOpenApi, values
from skein_drivers_openapi.driver import FORM, same_host
from skein_drivers_openapi.errors import unsent

VERSION = "0.1.0"
CHUNK = 1 << 16
BUILD = "number,url,result,building,timestamp,duration"
JOB = (
    "name,fullName,url,description,buildable,color,inQueue,nextBuildNumber,"
    "healthReport[description,score],jobs[name,url,color],lastBuild[number,url],"
    "lastSuccessfulBuild[number],lastFailedBuild[number],"
)
QUEUED = re.compile(r"/queue/item/(\d+)/?$")
AFTER_A_POST = (302, 303)


class JenkinsConfig(RequestConfig):
    """The settings: the address, the user and the API token."""

    # Needed, because nothing works without them.
    user: str = setting(doc="The name of the user.")
    token: str = setting(secret=True, doc="The API token of the user.")
    auth: str = setting("basic", doc="basic: the user and the API token.")
    builds: int = setting(10, doc="Builds that `job` gives, the newest first.")
    max_log: int = setting(100_000, doc="Signs of a log at most: its end is kept.")
    user_agent: str = setting(
        f"skein-drivers-jenkins/{VERSION}", doc="The name Jenkins sees in User-Agent."
    )

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.builds < 1 or self.max_log < 1:
            raise ValueError("builds and max_log are 1 or more")

    def _check_auth(self) -> None:
        if self.auth != "basic":
            raise ValueError("auth is basic")
        if not self.user or ":" in self.user:
            raise ValueError("user is a name without a colon")
        if not self.token:
            raise ValueError("token is needed: set its variable in the environment")


class JenkinsApi(Jenkins, OpenApiDriver):
    """Calls a Jenkins server."""

    class Config(JenkinsConfig):
        pass

    config: Config

    # ---- the capabilities -------------------------------------------------------------------

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_{name}")(**given)

    def _job(self, path: str) -> Any:
        tree = f"{JOB}builds[{BUILD}]{{0,{self.config.builds}}}"
        return self._read(f"{job_path(path)}/api/json", [("tree", tree)])

    def _build(self, path: str, number: int) -> Any:
        return self._read(f"{job_path(path)}/{int(number)}/api/json")

    def _build_log(self, path: str, number: int) -> Any:
        keep, size, text = self.config.max_log, 0, ""

        def take(response: httpx.Response) -> None:
            nonlocal size, text
            size, text = 0, ""
            for chunk in response.iter_text(CHUNK):
                size += len(chunk)
                text = (text + chunk)[-keep:]

        with self._client() as client:
            url = self._address("", f"{job_path(path)}/{int(number)}/consoleText")
            self._stream(client, "GET", url, take)
        if size > keep:
            self._more(f"the log has {size} signs, more than max_log: only its end is given")
        return {"text": text, "size": size, "truncated": size > len(text)}

    def _queue_item(self, id: int) -> Any:
        return self._read(f"/queue/item/{int(id)}/api/json")

    def _start(self, path: str, parameters: dict[str, Any] | None) -> Any:
        action = "build" if parameters is None else "buildWithParameters"
        response = self._post(f"{job_path(path)}/{action}", [], parameters)
        place = response.headers.get("location")
        queued = QUEUED.search(place or "")
        if not queued and response.status_code in AFTER_A_POST:
            # A refusal of the queue looks like this, and so does a scan of branches.
            text = (
                f"POST {self._shown(response.request.url)}: status {response.status_code} without "
                "a queue item: Jenkins may have started nothing; see the job"
            )
            data = {"status": response.status_code}
            raise DriverError(self._clean(text), kind="invalid_request", data=data)
        return {"queue_id": int(queued[1]) if queued else None, "url": place}

    def _stop(self, path: str, number: int) -> Any:
        self._post(f"{job_path(path)}/{int(number)}/stop", [], None)

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        if method != "POST":
            return super()._raw(method, given)
        path = values.raw_path(given["path"])
        query = values.pairs(given.get("params"))
        return self._data(self._post(path, query, given.get("body")))

    def _read(self, path: str, query: values.Pairs | None = None) -> Any:
        with self._client() as client:
            return self._data(self._send(client, "GET", self._address("", path), query or []))

    def _post(self, path: str, query: values.Pairs, body: Any) -> httpx.Response:
        media = "application/xml" if isinstance(body, str | bytes) else ""
        if isinstance(body, dict):
            media = FORM
            body = {k: values.text(v) for k, v in body.items() if v is not None}
        with self._client() as client:
            url = self._address("", path)
            return self._send(client, "POST", url, query, body=body, media=media)

    # ---- one request ------------------------------------------------------------------------

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        pair = f"{self.config.user}:{self.config.token}"
        if not (pair.isascii() and pair.isprintable()):
            raise unsent("the user or the token holds a character no header may have", "auth")
        encoded = base64.b64encode(pair.encode()).decode()
        self.secret(pair)
        self.secret(encoded)
        return {"Authorization": f"Basic {encoded}"}

    def _done(self, method: str, response: httpx.Response) -> bool:
        """Jenkins answers many a POST with a redirect to a page: the thing is done. A redirect
        to the login page says that the user or the token is wrong."""
        target = self._join(response, response.headers.get("location", ""))
        status = response.status_code
        if login_page(target.path):
            shown = f"{method} {self._shown(response.request.url)}"
            text = f"{shown}: status {status}: Jenkins asks to log in: see user and token"
            raise DriverError(self._clean(text), kind="auth", data={"status": status})
        return method == "POST" and status in AFTER_A_POST and same_host(target, response.url)

    def _data(self, response: httpx.Response) -> Any:
        return None if response.status_code in AFTER_A_POST else super()._data(response)


class ScriptedJenkins(Jenkins, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
