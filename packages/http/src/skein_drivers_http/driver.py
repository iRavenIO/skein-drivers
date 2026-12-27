"""`HttpApi`: the methods of the contract on the runtime of `skein-drivers-openapi`
(docs/http.md)."""

from __future__ import annotations

import re
from typing import Any

import httpx2 as httpx
from skein import setting

from skein_drivers_http.contract import Http
from skein_drivers_openapi import OpenApiDriver, RequestConfig, values
from skein_drivers_openapi.driver import same_host
from skein_drivers_openapi.errors import unsent

VERSION = "0.1.1"
METHODS = ("GET", "HEAD", "PUT", "DELETE", "POST", "PATCH")
PORTS = {"http": 80, "https": 443}
# They say where a request goes and where it ends, so a step does not set them.
OWN = {"host", "content-length", "transfer-encoding", "connection"}


class HttpConfig(RequestConfig):
    """The settings: those of one request, and the hosts."""

    user_agent: str = setting(
        f"skein-drivers-http/{VERSION}", doc="The name the service sees in User-Agent."
    )
    allowed_hosts: list[str] = setting(
        [],
        doc="Hosts that may be asked beside the one of base_url, as name or name:port. "
        "They never get the token.",
    )

    def __post_init__(self) -> None:
        super().__post_init__()
        for entry in self.allowed_hosts:
            if not re.fullmatch(r"([\w.-]+|\[[0-9A-Fa-f:.]+\])(:\d{1,5})?", entry):
                raise ValueError(
                    f"allowed_hosts holds {entry!r}: an entry is a host such as "
                    "files.example.com or localhost:8080, without a pattern"
                )


class HttpApi(Http, OpenApiDriver):
    """Calls a REST API."""

    class Config(HttpConfig):
        pass

    def get(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        return self._ask("GET", path, params, None, headers, full)

    def head(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        return self._ask("HEAD", path, params, None, headers, full)

    def put(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        return self._ask("PUT", path, params, body, headers, full)

    def delete(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        return self._ask("DELETE", path, params, body, headers, full)

    def post(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        return self._ask("POST", path, params, body, headers, full)

    def patch(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        return self._ask("PATCH", path, params, body, headers, full)

    def api(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """The capability of a method, for code outside a step."""
        if method.upper() not in METHODS:
            text = f"api knows {', '.join(METHODS)}, not {method!r}"
            raise unsent(text)
        given = {"body": body}
        if method.upper() in ("GET", "HEAD"):
            if body is not None:
                raise unsent(f"api sends no body with {method.upper()}")
            del given["body"]
        call = getattr(self, method.lower())
        return call(path, params, headers=headers, full=full, **given)

    def _ask(self, method: str, path: str, params: Any, body: Any, headers: Any, full: bool) -> Any:
        """One request: a path below `base_url`, or a whole address."""
        query = values.pairs(params)
        if "://" not in path.partition("?")[0]:
            address = self._address("", values.raw_path(path))
        else:
            url = _whole(path)
            address = str(url)
            if query:  # they come after the query of the address, not in its place
                query = [*url.params.multi_items(), *query]
        given = self._of_the_step(headers)
        with self._client() as client:
            response = self._send(client, method, address, query, given, body)
            data = self._data(response)
        if not full:
            return data
        return {
            "status": response.status_code,
            "headers": dict(response.headers),
            "body": None if method == "HEAD" else data,
        }

    def _of_the_step(self, headers: dict[str, Any] | None) -> dict[str, str]:
        """The headers a step gives. The one with the token stays the driver's."""
        auth = self.config.auth
        token = auth.partition(":")[2].lower() if auth.startswith("header:") else "authorization"
        own = OWN if auth == "none" else OWN | {token}
        found = {}
        for name, value in (headers or {}).items():
            if value is None:
                continue
            text = values.text(value)
            if name.lower() in own:
                why = "is set by the driver"
            elif not re.fullmatch(r"[A-Za-z0-9!#$%&'*+.^_`|~-]+", name):
                why = "is no name of a header"
            elif not (text.isascii() and text.isprintable()):
                why = "holds a character no header may have"
            else:
                found[name] = text
                continue
            text = self._clean(f"the header {name!r} {why}")
            raise unsent(text)
        return found

    def _refusal(self, url: httpx.URL) -> str:
        if same_host(url, httpx.URL(self._base())):
            return ""
        port = url.port or PORTS.get(url.scheme)
        for entry in self.config.allowed_hosts:
            allowed = httpx.URL(f"{url.scheme}://{entry}")
            if (url.host, port) == (allowed.host, allowed.port or PORTS.get(url.scheme)):
                return ""
        return f"{url.host}:{port} is neither the host of base_url nor one of allowed_hosts"

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        """The token is for the service of `base_url`, and for no other host."""
        return super()._auth(url) if same_host(url, httpx.URL(self._base())) else {}


def _whole(address: str) -> httpx.URL:
    try:
        url = httpx.URL(address)
    except httpx.InvalidURL:
        url = httpx.URL("")
    if url.scheme not in PORTS or not url.host or url.userinfo or url.fragment:
        # The address is not shown: a name in it can come with a password.
        text = "a whole address starts with http:// or https://, and has a host, no name and no #"
        raise unsent(text)
    return url
