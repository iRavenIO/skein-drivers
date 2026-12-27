"""`ArtifactoryApi`: the REST API of Artifactory on the runtime of `skein-drivers-openapi`, and
`ScriptedArtifactory`, its fake (docs/artifactory.md)."""

from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping
from contextvars import ContextVar
from pathlib import Path
from typing import Any
from urllib.parse import quote

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_artifactory.contract import Artifactory, refused
from skein_drivers_openapi import OpenApiDriver, RequestConfig, ScriptedOpenApi

VERSION = "0.1.0"
CHUNK = 1 << 20
SHA256 = re.compile(r"[0-9a-f]{64}")
SECRET_NAMES = ("apiKey", "access_token", "refresh_token", "reference_token", "token", "password")
LOGIN = ("login", "signin", "sign_in")
# The file that the next request sends; each thread has its own.
UPLOAD: ContextVar[Path | None] = ContextVar("skein_drivers_artifactory_upload", default=None)


class ArtifactoryConfig(RequestConfig):
    """The settings: the address and the access token."""

    user_agent: str = setting(
        f"skein-drivers-artifactory/{VERSION}",
        doc="The name Artifactory sees in User-Agent.",
    )


class ArtifactoryApi(Artifactory, OpenApiDriver):
    """Calls a JFrog Artifactory server."""

    class Config(ArtifactoryConfig):
        pass

    config: Config

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_do_{name}")(**given)

    def _real_path(self, path: str) -> str:
        return httpx.URL(self._base()).path.rstrip("/") + path

    # ---- reading ----------------------------------------------------------------------------

    def _do_item(self, path: str) -> Any:
        response = self._ask("GET", f"/api/storage/{_quoted(path)}")
        found = self._object(response)
        if "repo" not in found:
            raise self._wrong(response, "the answer is no item")
        return found

    def _do_properties(self, path: str) -> Any:
        try:
            response = self._ask("GET", f"/api/storage/{_quoted(path)}?properties")
        except DriverError as error:
            if error.kind != "not_found":
                raise
            self._do_item(path)  # it says not_found when the item is not there
            return {"properties": {}}
        found = self._object(response)
        if not isinstance(found.get("properties"), dict):
            raise self._wrong(response, "the answer has no properties")
        return found

    def _do_search(self, aql: str) -> Any:
        response = self._ask("POST", "/api/search/aql", body=aql, media="text/plain")
        found = self._object(response)
        if not isinstance(found.get("results"), list):
            raise self._wrong(response, "the answer has no results")
        cover = found.get("range")
        cut = isinstance(cover, dict) and bool(cover.get("notification"))
        if cut:
            self._more("the search reached a limit of the server: not every result is given")
        return {"results": found["results"], "range": found.get("range"), "truncated": cut}

    def _do_download(self, path: str, to: str) -> Any:
        item = self._do_item(path)
        wanted = (item.get("checksums") or {}).get("sha256", "")
        if "children" in item or not SHA256.fullmatch(wanted):
            text = f"{path!r} is no file with a SHA-256"
            raise DriverError(self._clean(text), kind="invalid_request")
        if self._local(to).is_dir():  # the name first: it may be a link that leads out
            to = str(Path(to) / path.rpartition("/")[2])
        target = self._target(to)
        check = ("sha256", wanted, "the file does not have the SHA-256 of the item")
        with self._client() as client:
            url = self._address("", f"/{_quoted(path)}")
            return self._save(client, "GET", url, [], None, target, check)

    # ---- changing ---------------------------------------------------------------------------

    def _do_deploy(self, file: str, path: str, properties: dict[str, Any] | None) -> Any:
        source = self._local(file)
        sha256, sha1 = hashlib.sha256(), hashlib.sha1()
        size = 0
        try:
            if not source.is_file():
                raise OSError("there is no such file")
            with source.open("rb") as stream:
                while chunk := stream.read(CHUNK):
                    sha256.update(chunk)
                    sha1.update(chunk)
                    size += len(chunk)
        except OSError as error:
            raise refused(f"cannot read {file}: {error}") from None
        matrix = "".join(
            f";{_escaped(name)}={_escaped(value)}"
            for name, values in (properties or {}).items()
            for value in (values if isinstance(values, list) else [values])
        )
        headers = {
            "X-Checksum-Sha256": sha256.hexdigest(),
            "X-Checksum-Sha1": sha1.hexdigest(),
            "Content-Type": "application/octet-stream",
            "Content-Length": str(size),
        }
        token = UPLOAD.set(source)
        try:
            response = self._ask(
                "PUT", f"/{_quoted(path)}{matrix}", headers=headers, done=(200, 201)
            )
        finally:
            UPLOAD.reset(token)
        found = self._object(response)
        if (found.get("checksums") or {}).get("sha256") != sha256.hexdigest():
            raise self._wrong(response, "the answer does not name the SHA-256 of the file")
        return {
            "path": path,
            "sha256": sha256.hexdigest(),
            "size": size,
            "download_url": found.get("downloadUri"),
        }

    def _do_set_properties(self, path: str, properties: dict[str, Any]) -> Any:
        pairs = []
        for name, value in properties.items():
            values = value if isinstance(value, list) else [value]
            pairs.append(f"{_escaped(name)}={','.join(map(_escaped, values))}")
        query = f"properties={';'.join(pairs)}&recursive=0"
        self._ask("PUT", f"/api/storage/{_quoted(path)}?{query}", done=(200, 204))
        return {"path": path, "set": True}

    def _do_delete(self, path: str) -> Any:
        if "children" in self._do_item(path):
            text = f"{path!r} is a folder: delete removes one file"
            raise DriverError(self._clean(text), kind="invalid_request")
        self._ask("DELETE", f"/{_quoted(path)}", done=(200, 202, 204))
        return {"path": path, "deleted": True}

    # ---- requests ---------------------------------------------------------------------------

    def _ask(
        self,
        method: str,
        path: str,
        headers: Mapping[str, str] | None = None,
        body: Any = None,
        media: str = "",
        done: tuple[int, ...] = (200,),
    ) -> httpx.Response:
        with self._client() as client:
            url = self._address("", path)
            response = self._send(client, method, url, [], headers, body, media)
        if response.status_code not in done:
            raise self._wrong(response, f"status {response.status_code} is not expected")
        return response

    def _try(self, client: httpx.Client, request: httpx.Request, shown: str) -> httpx.Response:
        """A file goes out piece by piece."""
        if (upload := UPLOAD.get()) is not None:
            try:
                stream = upload.open("rb")
            except OSError as error:
                raise refused(f"cannot read the file: {error}") from None
            with stream:
                request = client.build_request(
                    request.method,
                    request.url,
                    headers=request.headers,
                    content=iter(lambda: stream.read(CHUNK), b""),
                )
                return super()._try(client, request, shown)
        return super()._try(client, request, shown)

    def _wrong(self, response: httpx.Response, text: str) -> DriverError:
        shown = f"{response.request.method} {self._shown(response.request.url)}"
        return DriverError(self._clean(f"{shown}: {text}"), kind="unavailable")

    def _object(self, response: httpx.Response) -> dict[str, Any]:
        try:
            found = response.json()
        except ValueError:
            found = None
        if not isinstance(found, dict):
            raise self._wrong(response, "the answer is not a JSON object")
        return found

    def _done(self, method: str, response: httpx.Response) -> bool:
        """A redirect to a page to log in says that the token is not taken."""
        target = self._join(response, response.headers.get("location", ""))
        # A file is not judged by its name: `login.js` may be one.
        asked = response.request.url.path.rstrip("/").rpartition("/")[2]
        if self._saving_by_name() or target.path.rstrip("/").rpartition("/")[2] == asked:
            return False
        if target.path.rstrip("/").rpartition("/")[2].partition(".")[0] in LOGIN:
            shown = f"{method} {self._shown(response.request.url)}"
            text = f"{shown}: Artifactory asks to log in: see the token"
            data = {"status": response.status_code}
            raise DriverError(self._clean(text), kind="auth", data=data)
        return False

    def _data(self, response: httpx.Response) -> Any:
        """A raw answer may hold a key or a token: the core is told, so it is masked."""
        found = super()._data(response)
        self._tell(found)
        return found

    def _tell(self, found: Any) -> None:
        """Every secret of an answer, however deep it lies."""
        if isinstance(found, dict):
            for name, value in found.items():
                if name in SECRET_NAMES and isinstance(value, str):
                    self.secret(value)
                else:
                    self._tell(value)
        elif isinstance(found, list):
            for value in found:
                self._tell(value)


def _quoted(path: str) -> str:
    return "/".join(quote(part, safe="") for part in path.split("/"))


def _escaped(text: str) -> str:
    """A name or value of a property: the signs that part a list get a backslash before them."""
    return quote(re.sub(r"([,\\|=])", r"\\\1", text), safe="")


class ScriptedArtifactory(Artifactory, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
