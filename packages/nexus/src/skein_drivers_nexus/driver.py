"""`NexusApi`: the REST API of Nexus Repository on the runtime of `skein-drivers-openapi`, and
`ScriptedNexus`, its fake (docs/nexus.md)."""

from __future__ import annotations

import base64
from collections.abc import Mapping
from pathlib import Path
from typing import IO, Any
from urllib.parse import quote

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_nexus.contract import Nexus, refused
from skein_drivers_openapi import OpenApiDriver, RequestConfig, ScriptedOpenApi, values
from skein_drivers_openapi.connection import same_host
from skein_drivers_openapi.driver import MULTIPART
from skein_drivers_openapi.errors import unsent

VERSION = "0.1.0"
API = "/service/rest/v1"
CHECKS = ("sha256", "sha1")
SECRET_NAMES = ("apiKey", "password", "token", "passCode", "nameCode")
LOGIN = ("login", "signin", "sign_in")


class NexusConfig(RequestConfig):
    """The settings: the address, the user and the password."""

    base_url: str = setting(doc="The address of the server, for example https://nexus.example.com.")
    user: str | None = setting(None, doc="The user, or the name of a user token.")
    token: str | None = setting(
        None, secret=True, doc="The password of the user, or of the user token."
    )
    auth: str = setting("basic", doc="basic: a name and a password. none: as nobody.")
    max_pages: int = setting(100, doc="Pages of one list at most; more are left out.")
    user_agent: str = setting(
        f"skein-drivers-nexus/{VERSION}", doc="The name Nexus sees in User-Agent."
    )

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.max_pages < 1:
            raise ValueError("max_pages is 1 or more")

    def _check_auth(self) -> None:
        if self.auth not in ("basic", "none"):
            raise ValueError("auth is basic or none")
        if self.auth == "none":
            return
        if not self.user or ":" in self.user:
            raise ValueError("user is a name without a colon, or say auth: none")
        if not self.token:
            raise ValueError("token is needed: set its variable in the environment")


class NexusApi(Nexus, OpenApiDriver):
    """Calls a Nexus Repository server."""

    class Config(NexusConfig):
        pass

    config: Config

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_do_{name}")(**given)

    # ---- reading ----------------------------------------------------------------------------

    def _do_list_repositories(self) -> Any:
        response = self._ask("GET", f"{API}/repositories")
        found = self._json(response)
        if not isinstance(found, list):
            raise self._wrong(response, "the answer is no list")
        return found

    def _do_list_status(self) -> Any:
        self._ask("GET", f"{API}/status")
        return {"available": True}

    def _do_list_search(self, **given: Any) -> Any:
        return self._list(f"{API}/search", _query(**given))

    def _do_list_components(self, repository: str) -> Any:
        return self._list(f"{API}/components", values.query("repository", repository))

    def _do_list_search_assets(self, **given: Any) -> Any:
        return self._list(f"{API}/search/assets", _query(**given))

    def _do_list_search_assets_download(self, to: str, **given: Any) -> Any:
        found = self._do_list_search_assets(**given)
        if len(found["items"]) != 1 or found["truncated"]:
            text = f"the search finds {len(found['items'])} files: it has to find one"
            kind = "invalid_request" if found["items"] else "not_found"
            raise DriverError(text, kind=kind)
        asset = found["items"][0] if isinstance(found["items"][0], dict) else {}
        checks = asset.get("checksum") or {}
        name = next((name for name in CHECKS if checks.get(name)), "")
        if not name:
            raise DriverError("the file has no checksum to check", kind="invalid_request")
        address = self._file_address(str(asset.get("downloadUrl", "")))
        check = (name, checks[name], f"the file does not have the {name} of the search")
        with self._client() as client:
            return self._save(client, "GET", address, [], None, self._target(to), check)

    def _file_address(self, given: str) -> str:
        """The address of a file, as the search gave it: only on the server itself."""
        try:
            url = httpx.URL(given)
            fine = same_host(url, httpx.URL(self._base())) and not url.userinfo
        except (httpx.InvalidURL, ValueError):
            fine = False
        if not fine:
            text = "the address of the file is not on base_url: see the base URL of Nexus"
            raise DriverError(text, kind="invalid_request")
        return str(url)

    # ---- changing ---------------------------------------------------------------------------

    def _do_create_components(
        self, repository: str, files: dict[str, str], fields: dict[str, str] | None
    ) -> Any:
        streams: list[IO[bytes]] = []
        body: dict[str, Any] = dict(fields or {})
        try:
            for field, file in files.items():
                path = Path(self.project_root or Path.cwd(), file)
                try:
                    if not path.is_file():
                        raise OSError("there is no such file")
                    streams.append(path.open("rb"))
                except OSError as error:
                    raise refused(f"cannot read {file}: {error}") from None
                body[field] = (path.name, streams[-1])
            query = values.query("repository", repository)
            path_ = f"{API}/components"
            self._ask("POST", path_, query, body=body, media=MULTIPART, done=(204,))
        finally:
            for stream in streams:
                stream.close()
        return {"repository": repository, "stored": True}

    def _do_delete_components(self, id: str) -> Any:
        self._ask("DELETE", f"{API}/components/{quote(id, safe='')}", done=(200, 204))
        return {"id": id, "deleted": True}

    # ---- requests ---------------------------------------------------------------------------

    def _ask(
        self,
        method: str,
        path: str,
        query: values.Pairs | None = None,
        body: Any = None,
        media: str = "",
        done: tuple[int, ...] = (200,),
    ) -> httpx.Response:
        with self._client() as client:
            url = self._address("", path)
            response = self._send(client, method, url, query or [], None, body, media)
        if response.status_code not in done:
            raise self._wrong(response, f"status {response.status_code} is not expected")
        return response

    def _list(self, path: str, query: values.Pairs) -> Any:
        """Every page of a list: `continuationToken` goes back until it is empty."""
        found: list[Any] = []
        used: set[str] = set()
        token, pages = "", 0
        while True:
            more = [("continuationToken", token)] if token else []
            response = self._ask("GET", path, query + more)
            data = self._json(response)
            if not isinstance(data, dict) or not isinstance(data.get("items"), list):
                raise self._wrong(response, "the answer is no page of a list")
            found += data["items"]
            pages += 1
            token = data.get("continuationToken") or ""
            if not token:
                break
            if not isinstance(token, str) or token in used:
                raise self._wrong(response, "the next page was read already")
            used.add(token)
            if pages >= self.config.max_pages:
                self._more(f"{path} has more than max_pages ({pages}) pages: the rest is left out")
                return {"items": found, "truncated": True}
        if pages > 1:
            self.usage(pages=pages)
        return {"items": found, "truncated": False}

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        if self.config.auth == "none":
            return {}
        pair = f"{self.config.user}:{self.config.token}"
        if not (pair.isascii() and pair.isprintable()):
            raise unsent("the user or the token holds a character no header may have", "auth")
        encoded = base64.b64encode(pair.encode()).decode()
        self.secret(pair)
        self.secret(encoded)
        return {"Authorization": f"Basic {encoded}"}

    def _wrong(self, response: httpx.Response, text: str) -> DriverError:
        shown = f"{response.request.method} {self._shown(response.request.url)}"
        return DriverError(self._clean(f"{shown}: {text}"), kind="unavailable")

    def _json(self, response: httpx.Response) -> Any:
        try:
            return response.json()
        except ValueError:
            raise self._wrong(response, "the answer is not JSON") from None

    def _done(self, method: str, response: httpx.Response) -> bool:
        """A redirect to a page to log in says that the user or the password is not taken."""
        target = self._join(response, response.headers.get("location", ""))
        # A file is not judged by its name: `login.js` may be one.
        asked = response.request.url.path.rstrip("/").rpartition("/")[2]
        if self._saving_by_name() or target.path.rstrip("/").rpartition("/")[2] == asked:
            return False
        if target.path.rstrip("/").rpartition("/")[2].partition(".")[0] in LOGIN:
            shown = f"{method} {self._shown(response.request.url)}"
            text = f"{shown}: Nexus asks to log in: see user and token"
            data = {"status": response.status_code}
            raise DriverError(self._clean(text), kind="auth", data=data)
        return False

    def _data(self, response: httpx.Response) -> Any:
        """A raw answer may hold a key: the core is told, so it is masked."""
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


def _query(q: str | None, repository: str | None, params: Mapping[str, Any] | None) -> values.Pairs:
    return values.pairs({"q": q, "repository": repository, **(params or {})})


class ScriptedNexus(Nexus, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
