"""`OciApi`: the distribution protocol of a registry on the runtime of `skein-drivers-openapi`, and
`ScriptedOci`, its fake (docs/oci.md)."""

from __future__ import annotations

import base64
import hashlib
import json
import math
import re
import time
from collections.abc import Mapping
from contextvars import ContextVar
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_oci.contract import DIGEST, Oci, refused
from skein_drivers_openapi import OpenApiDriver, RequestConfig, ScriptedOpenApi
from skein_drivers_openapi.driver import NOT_MADE, same_host
from skein_drivers_openapi.errors import kind_of, unsent, wait_of

SHOWN_WHOLE = 300  # a message has at most so many characters
VERSION = "0.1.0"
INDEXES = (
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
)
MANIFESTS = (
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
    *INDEXES,
)
ACCEPT = {"Accept": ", ".join(MANIFESTS)}
# Registries whose token address is on another host, as they are known to everybody.
KNOWN_TOKEN_HOSTS = {
    "registry-1.docker.io": "auth.docker.io",
    "index.docker.io": "auth.docker.io",
    "registry.gitlab.com": "gitlab.com",
}
HOST = re.compile(r"(?:[A-Za-z0-9.-]+|\[[0-9A-Fa-f:]+\])(?::\d{1,5})?")
# A name with a value belongs to a challenge; a name alone begins one.
WORD = re.compile(r'([\w.~+/-]+)(?:\s*(=)\s*(?:"((?:[^"\\]|\\.)*)"|([^\s,]*)))?')
REPOSITORY_OF = re.compile(r"/v2/(.+)/(?:manifests|blobs|tags|referrers)/")
LOGIN = ("login", "signin", "sign_in")
MAX_CONFIG = 8 * 1024 * 1024  # of a manifest or a config that is read
MAX_DEPTH = 3  # of an index inside an index
SECRET_NAMES = ("token", "access_token", "refresh_token")
# What the request that is made now needs; each thread has its own.
# The Content-Type of the manifest that is written.
WRITTEN: ContextVar[str] = ContextVar("skein_drivers_oci_written", default="")
# Whether the answer that comes is read up to MAX_CONFIG only.
BOUNDED: ContextVar[bool] = ContextVar("skein_drivers_oci_bounded", default=False)


class OciConfig(RequestConfig):
    """The settings: the registry, the name, and where a password may go."""

    base_url: str = setting(doc="The address of the registry, for example https://ghcr.io.")
    user: str | None = setting(None, doc="The name of the user. Not needed with auth none.")
    token: str | None = setting(
        None, secret=True, doc="The password or token of the user. Not needed with auth none."
    )
    auth: str = setting("basic", doc="basic: a name and a password or token. none: as nobody.")
    token_hosts: list[str] = setting(
        [],
        doc="Hosts beside the registry that may get the password, as host or host:port.",
    )
    page_size: int = setting(100, doc="Entries of one page of a list. 0: as the registry likes.")
    max_pages: int = setting(100, doc="Pages of one list at most; more are left out.")
    user_agent: str = setting(
        f"skein-drivers-oci/{VERSION}", doc="The name the registry sees in User-Agent."
    )

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.max_pages < 1 or self.page_size < 0:
            raise ValueError("max_pages is 1 or more, page_size 0 or more")
        if not all(HOST.fullmatch(host) for host in self.token_hosts):
            raise ValueError("token_hosts are names of hosts, as host or host:port")

    def _check_auth(self) -> None:
        if self.auth not in ("basic", "none"):
            raise ValueError("auth is basic or none")
        if self.auth == "none":
            return
        if not self.user or ":" in self.user:
            raise ValueError("user is a name without a colon, or say auth: none")
        if not self.token:
            raise ValueError("token is needed: set its variable in the environment")


class OciApi(Oci, OpenApiDriver):
    """Calls a container registry."""

    class Config(OciConfig):
        pass

    config: Config
    _held: dict[tuple[str, str], tuple[str, float]] | None = None  # header, good until

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_do_{name}")(**given)

    def _real_path(self, path: str) -> str:
        return httpx.URL(self._base()).path.rstrip("/") + path

    # ---- reading ----------------------------------------------------------------------------

    def _do_tags(self, repository: str) -> Any:
        data, tags, cut = self._list(f"/v2/{repository}/tags/list", "tags")
        return {"name": data.get("name", repository), "tags": tags, "truncated": cut}

    def _do_manifest(self, repository: str, reference: str) -> Any:
        digest, kind, _, found = self._manifest(repository, reference)
        return {"digest": digest, "media_type": kind, "manifest": found}

    def _do_digest(self, repository: str, reference: str) -> Any:
        path = f"/v2/{repository}/manifests/{reference}"
        response = self._ask("HEAD", path, headers=ACCEPT)
        said = response.headers.get("docker-content-digest", "")
        if not said:  # the registry does not say it: read the manifest and count
            return {"digest": self._manifest(repository, reference)[0]}
        if not DIGEST.fullmatch(said) or (":" in reference and said != reference):
            raise self._wrong(response, "the registry names a digest that does not fit")
        return {"digest": said}

    def _do_image_config(self, repository: str, reference: str, platform: str) -> Any:
        digest, kind, _, manifest = self._manifest(repository, reference)
        if kind in INDEXES or "manifests" in manifest:
            digest, manifest = self._image_of(repository, manifest, platform)
        described = manifest.get("config")
        described = described if isinstance(described, dict) else {}
        blob, size = described.get("digest"), described.get("size")
        if not (isinstance(blob, str) and DIGEST.fullmatch(blob)):
            raise DriverError(f"{repository}: the manifest has no config", kind="invalid_request")
        response = self._bounded_get(f"/v2/{repository}/blobs/{blob}")
        if _digest(response.content, blob) != blob:
            raise self._wrong(response, "the config does not fit its digest")
        if not isinstance(size, int) or len(response.content) != size:
            raise self._wrong(response, "the config does not have the size of the manifest")
        found = self._object(response)
        inner = found.get("config")
        inner = inner if isinstance(inner, dict) else {}
        return {
            "digest": digest,
            "config_digest": blob,
            "os": found.get("os"),
            "architecture": found.get("architecture"),
            "created": found.get("created"),
            "user": inner.get("User") or "",
            "labels": inner.get("Labels") or {},
            "config": found,
        }

    def _image_of(
        self, repository: str, index: Mapping[str, Any], wanted: str
    ) -> tuple[str, dict[str, Any]]:
        """The digest and the manifest of the image for `wanted`, in this index or in one
        inside it."""
        names: list[str] = []
        seen: set[str] = set()
        too_deep = False

        def search(index: Mapping[str, Any], depth: int) -> tuple[str, dict[str, Any]] | None:
            nonlocal too_deep
            for digest in self._entries(index, wanted, names):
                if digest in seen:
                    continue
                seen.add(digest)
                found, kind, _, manifest = self._manifest(repository, digest)
                if not (kind in INDEXES or "manifests" in manifest):
                    return found, manifest
                if depth == MAX_DEPTH:
                    too_deep = True
                elif image := search(manifest, depth + 1):
                    return image
            return None

        if image := search(index, 1):
            return image
        if too_deep:
            text = f"{repository}: an index inside an index, more than {MAX_DEPTH} deep"
            text = self._clean(text)
        else:
            said = ", ".join(names) or "none"
            text = self._clean(f"there is no image for {wanted}: there are ", said)
        raise DriverError(text, kind="invalid_request")

    def _entries(self, index: Mapping[str, Any], wanted: str, names: list[str]) -> list[str]:
        """What may lead to the image: the entries for `wanted` first, then the inner indexes.
        `names` gets the platforms that are there."""
        entries = index.get("manifests")
        matching: list[str] = []
        inner: list[str] = []
        for entry in entries if isinstance(entries, list) else [None]:
            of = (entry.get("platform") if isinstance(entry, dict) else None) or {}
            digest = entry.get("digest") if isinstance(entry, dict) else None
            good = isinstance(digest, str) and DIGEST.fullmatch(digest)
            if not (isinstance(entry, dict) and isinstance(of, dict) and good):
                raise DriverError("the index of the image is malformed", kind="invalid_request")
            if of:
                name = f"{of.get('os')}/{of.get('architecture')}"
                full = f"{name}/{of['variant']}" if of.get("variant") else name
                names.append(full)
                if wanted in (name, full):
                    matching.append(str(digest))
                    continue
            if entry.get("mediaType") in INDEXES:
                inner.append(str(digest))
        return matching + inner

    def _do_referrers(self, repository: str, digest: str) -> Any:
        try:
            _, found, cut = self._list(f"/v2/{repository}/referrers/{digest}", "manifests")
        except DriverError as error:
            if error.kind != "not_found":
                raise
            found, cut = self._older_referrers(repository, digest), False
        return {"manifests": found, "truncated": cut}

    def _older_referrers(self, repository: str, digest: str) -> list[Any]:
        """A registry without the address for referrers keeps them under a tag."""
        algorithm, _, encoded = digest.partition(":")
        try:
            found = self._manifest(repository, f"{algorithm}-{encoded[:64]}")[3]
        except DriverError as error:
            if error.kind != "not_found":
                raise
            # None, but only when the image itself is there.
            self._ask("HEAD", f"/v2/{repository}/manifests/{digest}", headers=ACCEPT)
            return []
        listed = found.get("manifests") or []
        if not isinstance(listed, list):
            raise DriverError("the list of referrers is malformed", kind="invalid_request")
        return listed

    # ---- changing ---------------------------------------------------------------------------

    def _do_tag(self, repository: str, reference: str, tag: str) -> Any:
        digest, kind, content, _ = self._manifest(repository, reference)
        token = WRITTEN.set(kind)
        try:
            response = self._ask(
                "PUT",
                f"/v2/{repository}/manifests/{tag}",
                body=content,
                media="application/octet-stream",
                done=(200, 201, 204),
            )
        finally:
            WRITTEN.reset(token)
        said = response.headers.get("docker-content-digest", digest)
        if said != digest:
            raise self._wrong(response, "the registry stored another digest than the one read")
        return {"digest": digest, "tag": tag}

    def _do_delete(self, repository: str, digest: str) -> Any:
        if not DIGEST.fullmatch(digest):
            raise refused(f"{digest!r} is not a digest")
        self._ask("DELETE", f"/v2/{repository}/manifests/{digest}", done=(200, 202, 204))
        return {"digest": digest, "deleted": True}

    # ---- requests ---------------------------------------------------------------------------

    def _ask(
        self,
        method: str,
        path: str,
        query: list[tuple[str, str]] | None = None,
        headers: Mapping[str, str] | None = None,
        body: Any = None,
        media: str = "",
        done: tuple[int, ...] = (200,),
    ) -> httpx.Response:
        with self._client() as client:
            url = self._address("", path)
            response = self._send(client, method, url, query or [], headers, body, media)
        if response.status_code not in done:
            raise self._wrong(response, f"status {response.status_code} is not expected")
        return response

    def _bounded_get(self, path: str, headers: Mapping[str, str] | None = None) -> httpx.Response:
        """A manifest or a config: more than MAX_CONFIG of it is not read."""
        token = BOUNDED.set(True)
        try:
            return self._ask(
                "GET", path, headers={**(headers or {}), "Accept-Encoding": "identity"}
            )
        finally:
            BOUNDED.reset(token)

    def _once_sent(
        self, client: httpx.Client, request: httpx.Request, shown: str
    ) -> httpx.Response:
        if not BOUNDED.get():
            return super()._try(client, request, shown)
        content = bytearray()
        try:
            response = client.send(request, stream=True)
            try:
                for chunk in response.iter_bytes(65536):
                    content += chunk
                    if len(content) > MAX_CONFIG:
                        text = f"{shown}: the answer is too large: more than {MAX_CONFIG} bytes"
                        raise DriverError(text, kind="invalid_request")
            finally:
                response.close()
        except NOT_MADE as error:
            raise unsent(self._clean(f"{shown}: cannot connect: {error}"), "unavailable") from None
        except httpx.TimeoutException:
            raise DriverError(f"{shown}: no answer in time", kind="timeout") from None
        except httpx.HTTPError as error:
            text = self._clean(f"{shown}: the connection failed: {error}")
            raise DriverError(text, kind="unavailable") from None
        dropped = ("content-encoding", "content-length", "transfer-encoding")
        kept = [(k, v) for k, v in response.headers.multi_items() if k.lower() not in dropped]
        status = response.status_code
        return httpx.Response(status, headers=kept, content=bytes(content), request=request)

    def _wrong(self, response: httpx.Response, text: str) -> DriverError:
        shown = f"{response.request.method} {self._shown(response.request.url)}"
        return DriverError(self._clean(f"{shown}: {text}"), kind="unavailable")

    def _object(self, response: httpx.Response) -> dict[str, Any]:
        try:
            found = json.loads(response.content)
        except ValueError:
            found = None
        if not isinstance(found, dict):
            raise self._wrong(response, "the answer is not a JSON object")
        return found

    def _manifest(self, repository: str, reference: str) -> tuple[str, str, bytes, dict[str, Any]]:
        """The digest, the media type, the exact bytes and the content of a manifest."""
        path = f"/v2/{repository}/manifests/{reference}"
        response = self._bounded_get(path, ACCEPT)
        content = response.content
        said = response.headers.get("docker-content-digest", "")
        wanted = [named for named in (reference if ":" in reference else "", said) if named]
        for named in wanted:
            if not DIGEST.fullmatch(named) or _digest(content, named) != named:
                raise self._wrong(response, "the content does not fit its digest")
        found = self._object(response)
        kind = response.headers.get("content-type", "").partition(";")[0].strip().lower()
        kind = kind if kind in MANIFESTS else str(found.get("mediaType", ""))
        if found.get("schemaVersion") != 2 or kind not in MANIFESTS:
            raise self._wrong(response, "the answer is no manifest this driver knows")
        return wanted[0] if wanted else _digest(content, "sha256:"), kind, content, found

    def _list(self, path: str, key: str) -> tuple[dict[str, Any], list[Any], bool]:
        """Every page of a list: the last answer, the entries, and whether some are left out."""
        url = self._address("", path)
        query = [("n", str(self.config.page_size))] if self.config.page_size else []
        found: list[Any] = []
        seen: set[str] = set()
        pages = 0
        while True:
            with self._client() as client:
                response = self._send(client, "GET", url, query)
            data = self._object(response)
            here = data.get(key)
            if response.status_code != 200 or not (
                isinstance(here, list) or (here is None and (key in data or "name" in data))
            ):
                raise self._wrong(response, "the answer is no list")
            found += here or []
            pages += 1
            seen.add(str(response.request.url))
            following = response.links.get("next", {}).get("url")
            if not following:
                break
            if pages >= self.config.max_pages:
                self._more(f"{path} has more than max_pages ({pages}) pages: the rest is left out")
                return data, found, True
            url, query = self._next(response, following), []
            if url in seen or httpx.URL(url).path != response.request.url.path:
                raise self._wrong(response, "the next page is not a new page of this list")
        if pages > 1:
            self.usage(pages=pages)
        return data, found, False

    def _done(self, method: str, response: httpx.Response) -> bool:
        """A redirect to a page to log in says that the registry does not know who asks."""
        target = self._join(response, response.headers.get("location", ""))
        last = target.path.rstrip("/").rpartition("/")[2].partition(".")[0]
        if last in LOGIN and "/v2/" not in target.path:
            shown = f"{method} {self._shown(response.request.url)}"
            text = f"{shown}: the registry asks to log in: see user and token"
            data = {"status": response.status_code}
            raise DriverError(self._clean(text), kind="auth", data=data)
        return False

    def _data(self, response: httpx.Response) -> Any:
        """A raw answer may hold a token: the core is told, so it is masked."""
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

    # ---- who asks ---------------------------------------------------------------------------

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        return {}  # the registry says first what it wants: see `_try`

    def _try(self, client: httpx.Client, request: httpx.Request, shown: str) -> httpx.Response:
        """One request, and after a 401 one more with what the registry asked for. A request
        that was answered 401 did nothing, so it may be sent again."""
        if written := WRITTEN.get():
            request.headers["Content-Type"] = written
        if not same_host(request.url, httpx.URL(self._base())):
            return self._once_sent(client, request, shown)  # nothing about who asks goes there
        if self._held is None:
            self._held = {}
        found = REPOSITORY_OF.search(request.url.path)
        action = "pull" if request.method in ("GET", "HEAD") else request.method
        key = (found[1] if found else request.url.path, action)
        held = self._held.get(key)
        if held and held[1] > time.monotonic():
            request.headers["Authorization"] = held[0]
        response = self._once_sent(client, request, shown)
        if response.status_code != 401:
            return response
        self._held.pop(key, None)
        asked = _challenges(response.headers.get_list("www-authenticate"))
        if "bearer" in asked:
            header, until = self._token(asked["bearer"], shown)
        elif "basic" in asked and self.config.auth == "basic":
            header, until = self._basic(), math.inf
        else:
            return response
        request.headers["Authorization"] = header
        response = self._once_sent(client, request, shown)
        if response.status_code != 401:
            self._held[key] = (header, until)
        return response

    def _basic(self) -> str:
        pair = f"{self.config.user}:{self.config.token}"
        if not (pair.isascii() and pair.isprintable()):
            raise unsent("the user or the token holds a character no header may have", "auth")
        encoded = base64.b64encode(pair.encode()).decode()
        self.secret(pair)
        self.secret(encoded)
        return f"Basic {encoded}"

    def _token_address(self, realm: str) -> httpx.URL:
        """Where a token is asked for, when the password may go there: the registry's own
        address, or https on a host that is in `token_hosts` or known for this registry."""
        base = httpx.URL(self._base())
        try:
            url = httpx.URL(realm)
            port = url.port or 443
        except (httpx.InvalidURL, ValueError):
            url, port = httpx.URL(""), 0
        if url.host and not url.userinfo:
            if same_host(url, base):
                return url
            own = [KNOWN_TOKEN_HOSTS.get(base.host, "")]
            allowed = [httpx.URL(f"https://{h}") for h in [*own, *self.config.token_hosts] if h]
            if url.scheme == "https" and any(
                (url.host, port) == (one.host, one.port or 443) for one in allowed
            ):
                return url
        where = url.host or "no host"
        asked = "the registry names an address for the token"
        advice = "which may not get the password: it needs https, and its host in token_hosts"
        text = f"{asked} on {where}, {advice}"
        if len(text) <= SHOWN_WHOLE:
            text = self._clean(text)
        else:  # the advice first: a long host would push it out of the message
            text = self._clean(f"{asked}, {advice}. The host: ", where)
        raise DriverError(text, kind="auth", data={"status": 401})

    def _token(self, asked: Mapping[str, str], shown: str) -> tuple[str, float]:
        """A token for what the registry asked, and the time until which it is good."""
        url = self._token_address(asked.get("realm", ""))
        query: list[tuple[str, Any]] = list(url.params.multi_items())
        if "service" in asked:
            query.append(("service", asked["service"]))
        query += [("scope", scope) for scope in asked.get("scope", "").split()]
        headers = {"User-Agent": self.config.user_agent}
        if self.config.auth == "basic":
            headers["Authorization"] = self._basic()
        where = f"{shown}: the request for a token to {url.host}"
        try:
            with self._login_client(str(url)) as client:
                reply = client.get(url.copy_with(query=None), params=query, headers=headers)
        except httpx.TimeoutException:
            raise DriverError(f"{where}: no answer in time", kind="timeout") from None
        except httpx.HTTPError as error:
            raise DriverError(self._clean(f"{where}: {error}"), kind="unavailable") from None
        status = reply.status_code
        if status != 200:
            kind = "auth" if 300 <= status < 400 else kind_of(status, reply.headers)
            raise DriverError(
                self._clean(f"{where}: status {status}: see user and token"),
                kind=kind,
                data={"status": status},
                retry_after_s=wait_of(kind, reply.headers),
            )
        try:
            said = reply.json()
            token = said.get("token") or said.get("access_token")
            lasts = float(said["expires_in"] if said.get("expires_in") is not None else 60)
        except (ValueError, TypeError, AttributeError):
            token, lasts = None, 0.0
        if not (isinstance(token, str) and token.isascii() and token.isprintable()):
            raise DriverError(f"{where}: the answer holds no token", kind="auth")
        for name in SECRET_NAMES:
            if isinstance(said.get(name), str):
                self.secret(said[name])
        return f"Bearer {token}", time.monotonic() + lasts - min(10.0, lasts / 10)


def _challenges(headers: list[str]) -> dict[str, dict[str, str]]:
    """The challenges of `WWW-Authenticate`, by their scheme, each with its own values."""
    found: dict[str, dict[str, str]] = {}
    for header in headers:
        current: dict[str, str] = {}
        for name, equals, quoted, plain in WORD.findall(header):
            if equals:
                current[name.lower()] = quoted or plain
            else:
                current = found.setdefault(name.lower(), {})
    return found


def _digest(content: bytes, like: str) -> str:
    """The digest of the content, with the algorithm of `like`."""
    algorithm = "sha512" if like.startswith("sha512:") else "sha256"
    return f"{algorithm}:{hashlib.new(algorithm, content).hexdigest()}"


class ScriptedOci(Oci, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
