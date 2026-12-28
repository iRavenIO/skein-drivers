"""`OpenApiDriver`: what every generated driver shares (docs/openapi.md)."""

from __future__ import annotations

import base64
import contextlib
import inspect
import io
import re
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any, ClassVar
from urllib.parse import unquote

import httpx2 as httpx
from skein import Settings, setting
from skein.sdk.calls import current
from skein.sdk.driver import DriverError, capability_flags

from skein_drivers_openapi import connection, download, graphql, logs, values
from skein_drivers_openapi.connection import LOCAL
from skein_drivers_openapi.connection import same_host as same_host  # http and slack use it
from skein_drivers_openapi.errors import (
    bare,
    kind_of,
    message_of,
    short,
    unsent,
    wait_of,
    with_answer,
    without_secrets,
)
from skein_drivers_openapi.login import Login
from skein_drivers_openapi.methods import (
    GRAPHQL,
    RAW,
    READ_ONLY,
    Generated,
    fits,
    flag_of,
)
from skein_drivers_openapi.paging import Page, Paging, entries

VERSION = "0.8.0"
MAX_REDIRECTS = 5
HEAD_BYTES = 512  # of an answer, for `_check_answer`
# A shorter value is never taken for a secret: the core replaces it in every output of the job,
# and a common word would ruin them.
MIN_SECRET = 8
# The end of an address that leads to the API, which the pages of the service are not under.
API_PART = re.compile(r"/api(/v\d+|/0)?/?$")
# The connection to the service was never made, so no request left. A proxy that refuses has not
# passed it on.
NOT_MADE = (httpx.ConnectError, httpx.ConnectTimeout, httpx.ProxyError)
FORM, MULTIPART = "application/x-www-form-urlencoded", "multipart/form-data"


def is_json(kind: str) -> bool:
    return kind == "application/json" or kind.endswith("+json")


class RequestConfig(Settings):
    """The settings of one request: the part that every driver on this runtime has."""

    base_url: str = setting(doc="The address of the service, for example https://api.example.com.")
    token: str | None = setting(
        None, secret=True, doc="The token. With basic: name:password. Not needed with auth none."
    )
    ca_file: str | None = setting(
        None, doc="A file with certificates that are trusted beside the public ones."
    )
    client_certificate: str | None = setting(
        None, doc="A file with the certificate that shows the server who asks."
    )
    client_key: str | None = setting(
        None, secret=True, doc="The key of client_certificate, as text. None: it is in that file."
    )
    auth: str = setting("bearer", doc="bearer, basic, header:<name> or none.")
    timeout: float = setting(30.0, doc="Seconds without an answer before a request gives up.")
    max_answer_mb: int = setting(
        64, doc="An answer above this many MB is refused, so that it does not fill the memory."
    )
    user_agent: str = setting(
        f"skein-drivers-openapi/{VERSION}", doc="The name the service sees in User-Agent."
    )

    def __post_init__(self) -> None:
        try:
            url = httpx.URL(self.base_url)
        except httpx.InvalidURL:
            url = httpx.URL("")
        plain = not (url.query or url.fragment or url.userinfo)
        if connection.socket_of(self.base_url):
            web = not url.host and url.path.startswith("/") and url.path != "/"
        else:
            web = url.scheme in ("http", "https") and bool(url.host)
        if not (web and plain):
            raise ValueError(
                "base_url is an http or https address, or unix:///path/to/socket, "
                "without a name, ? or #"
            )
        if self.client_key and not self.client_certificate:
            raise ValueError("client_key is the key of client_certificate, which is not set")
        self._check_auth()
        if self.timeout <= 0:
            raise ValueError("timeout is above 0")
        if self.max_answer_mb < 1:
            raise ValueError("max_answer_mb is 1 or more")

    def _check_auth(self) -> None:
        """What `auth` needs. A driver with a way in of its own overrides it."""
        if self.auth not in ("bearer", "basic", "none") and not re.fullmatch(
            r"header:[A-Za-z0-9-]+", self.auth
        ):
            raise ValueError("auth is bearer, basic, header:<name> or none")
        if self.auth != "none" and not self.token:
            raise ValueError(
                f"auth {self.auth} needs a token: set its variable in the environment, "
                "or say auth: none"
            )


class OpenApiConfig(RequestConfig):
    """The settings of a generated driver."""

    page_size: int = setting(100, doc="Entries of one page of a list. 0: as the service likes.")
    max_pages: int = setting(100, doc="Pages of one list at most; more are left out.")

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.max_pages < 1 or self.page_size < 0:
            raise ValueError("max_pages is 1 or more, page_size 0 or more")


class OpenApiDriver(Generated):
    """The base of a generated driver: `class PetsApi(Pets, OpenApiDriver)`. The contract holds
    `operations` and `server`; this class turns each capability into its request. A capability
    written by hand in the subclass is kept."""

    class Config(OpenApiConfig):
        pass

    config: Any  # the `Config` of the subclass; the core sets it before a capability runs
    paging: ClassVar[Paging | None] = None
    headers: ClassVar[dict[str, str]] = {}  # sent with every request
    # The operations whose answer holds a fresh secret, with the names of its fields. A key is
    # the name of an operation, or `POST /path/{id}` for what only a raw call reaches. No other
    # answer is looked at: what outsiders write into it must not choose what gets masked.
    fresh_secrets: ClassVar[dict[str, tuple[str, ...]]] = {}
    # A path that holds a secret: from its first group to the end. It is matched against
    # `values.normal_path`, so write it with single `/` and `re.IGNORECASE`.
    secret_path: ClassVar[re.Pattern[str] | None] = None
    # The paths of the pages where one logs in. A redirect there is an error of the kind `auth`.
    login_paths: ClassVar[tuple[str, ...]] = ()
    # An answer of JSON can be an error: it is looked at before the file gets its name.
    judges_json: ClassVar[bool] = False
    idempotency_header: ClassVar[str] = ""  # the service's name for an idempotency key
    slashed: ClassVar[frozenset[str]] = frozenset()  # path arguments that may hold `/`
    _keys_sent = 0
    _made: tuple[str, ...] = ()  # the secrets that the driver made itself
    _trusted: connection.Trust | None = None
    _signed_in: Login | None = None

    # ---- one capability -------------------------------------------------------------------

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        self._tell_given(capability, params)
        try:
            super().precheck(capability, params)
        except DriverError as error:
            if self.secret_path is None:
                raise
            raise unsent(self._clean(str(error))) from None

    def _tell_given(self, capability: str, params: Mapping[str, Any]) -> None:
        """Tell the core about the secrets among the arguments, before anything looks at them:
        an error may name what it refuses."""
        if capability in RAW:
            self._tell_path(params["path"])

    def _tell_path(self, path: str) -> bool:
        """Tell the secret of a path, in the spelling it has there and decoded, and say
        whether there is one."""
        if self.secret_path is None:
            return False
        text, starts = values.normal_path(path)
        if not (found := self.secret_path.search(text)):
            return False
        raw = path[starts[found.start(1)] :]
        forms = [raw, unquote(raw)]
        # and without what follows it: the service may name the secret alone
        forms += [re.split(r"[/?#]|%2[Ff]|%3[Ff]|%23", form)[0] for form in forms]
        for form in forms:
            self._tell(form)
        return True

    def _tell(self, value: str) -> None:
        """A secret among the arguments. A short one is masked in paths only."""
        if len(value.strip()) >= MIN_SECRET:
            self.secret(value.strip())

    @property
    def _a_file(self) -> bool:
        """Whether the call that runs reads the content of a file; each thread has its own."""
        return download.A_FILE.get()

    @_a_file.setter
    def _a_file(self, value: bool) -> None:
        download.A_FILE.set(value)

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        if name == "api_download":
            return self._api_download(**given)
        if name in GRAPHQL:
            return graphql.ask(self, self._graphql_address(), given["query"], given["variables"])
        return self._raw(RAW[name], given) if name in RAW else self._operation(name, given)

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        """One request, one answer: a raw call does not follow pages."""
        self._a_file = False
        self._tell_path(given["path"])
        try:
            path = values.raw_path(given["path"])
        except DriverError as error:
            raise unsent(self._clean(str(error))) from None
        query = values.pairs(given.get("params"))
        with self._client() as client:
            url = self._address("", path)
            return self._data(self._send(client, method, url, query, body=given.get("body")))

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        operation = self.operations[name]
        method, path = operation["method"], operation["path"]
        query: values.Pairs = []
        headers: dict[str, str] = {}
        sent: set[str] = set()
        known: set[str] = set()
        for argument, place in operation.get("params", {}).items():
            where, _, wire = place.partition(" ")
            value = given[argument]
            known.add(wire)
            if where == "path":
                part = values.path_parts if argument in self.slashed else values.path_value
                path = path.replace(f"{{{wire}}}", part(argument, value))
            elif value is None:
                continue
            elif where == "header":
                headers[wire] = values.header_value(argument, value)
            else:
                query += values.query(wire, value, where)
                sent.add(wire)
        url = self._address(name, path)
        media, body = operation.get("body", ""), given.get("body")
        unsafe = bool(operation.get("unsafe"))
        # Pages are more requests, and each would do the thing again.
        paging = None
        self._a_file = self._as_it_is(name, given)
        if method == "GET" and not unsafe and not self._a_file:
            paging = self._paging_of(name, given)
        try:
            with self._client() as client:
                if paging is not None and paging.param not in sent:
                    size = paging.size(self.config.page_size)
                    if size and paging.size_param in known - sent:
                        query.append((paging.size_param, str(size)))
                    query += self._first_page(paging, name, known, dict(query))
                    return self._pages(client, url, query, headers, paging)
                found = self._send(client, method, url, query, headers, body, media, unsafe=unsafe)
                return self._file(found) if self._a_file else self._data(found)
        finally:
            self._a_file = False  # a driver's own method sends without setting it

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        """Whether the answer is the content of a file: then a file of JSON stays its text."""
        return False

    def _file(self, response: httpx.Response) -> Any:
        kind = response.headers.get("content-type", "").partition(";")[0].strip().lower()
        return response.text if is_json(kind) and response.content else self._data(response)

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        """How an operation gives its list, or None when a call is one request. `given` are the
        arguments. A service with more than one style overrides it."""
        return self.paging

    def _first_page(
        self, paging: Paging, name: str, known: set[str], sent: Mapping[str, str]
    ) -> values.Pairs:
        """What asks for the first page of a list, beside its size: `known` are the parameters
        of the operation, `sent` those that the request has. A service that has better pages for
        some lists overrides it."""
        return values.pairs(paging.start()) if paging.param in known else []

    def _pages(
        self,
        client: httpx.Client,
        url: str,
        query: values.Pairs,
        headers: dict[str, str],
        paging: Paging,
    ) -> Any:
        """Every page as one answer: the last one, with the entries of all."""
        found: list[Any] = []
        first = number = 0
        origin = httpx.URL(url)
        shown = self._shown(origin)
        asked: set[tuple[str, tuple[tuple[str, str], ...]]] = set()
        while True:
            now = (str(url), tuple(query))
            if now in asked:
                text = f"{shown} gives a page again that was read already"
                raise DriverError(text, kind="unavailable")
            asked.add(now)
            number += 1
            response = self._send(client, "GET", url, query, headers)
            data = self._data(response)
            here = entries(data, paging.items)
            if here is None and number > 1:
                raise DriverError(f"page {number} of {shown} holds no list", kind="unavailable")
            count = len(here or [])
            first = first or count
            links = {
                rel: link["url"]
                for rel, link in response.links.items()
                # Sentry names a next page also after the last one, and marks it.
                if rel and "url" in link and link.get("results") != "false"
            }
            seen = len(found) + count
            following = paging.after(
                Page(data, links, count, first, number, seen, response.headers)
            )
            if here is None:
                if following is not None:
                    self._more(f"only the first page of {shown}: the answer has no single list")
                return data
            found += here
            if following is None or number >= self.config.max_pages:
                break
            if isinstance(following, str):
                url, query = self._next(response, following), []
                # `response.url` is where a redirect ended, and the token does not follow there.
                if not same_host(httpx.URL(url), origin):
                    text = f"the next page is on another host: {httpx.URL(url).host}"
                    raise DriverError(text, kind="invalid_request")
            else:
                names = set(following)
                query = [p for p in query if p[0] not in names] + values.pairs(following)
        if following is not None:
            self._more(f"{shown} has more than max_pages ({number}) pages: the rest is left out")
        if number > 1:
            self.usage(pages=number)
        here[:] = found
        return data

    def _more(self, message: str) -> None:
        self.usage(truncated=True)
        if self.log is not None:
            self.log.warning(message.replace("%", "%%"))

    def _next(self, response: httpx.Response, address: str) -> str:
        found = self._join(response, address)
        if not same_host(found, response.url):
            text = f"the next page is on another host: {found.host}"
            raise DriverError(text, kind="invalid_request")
        return str(found)

    # ---- one request ----------------------------------------------------------------------

    def _client(self) -> httpx.Client:
        config = self.config
        return connection.client(config.base_url, config.timeout, self._trust())

    def _login_client(self, address: str) -> httpx.Client:
        """For the request for a token: no client certificate, and never the socket."""
        trusted = connection.Trust(self._trust().others, None)
        return connection.client(address, self.config.timeout, trusted)

    def _trust(self) -> connection.Trust:
        config = self.config
        if self._trusted is None:
            self._trusted = connection.trust(
                config.ca_file,
                config.client_certificate,
                config.client_key,
                self.project_root or Path.cwd(),
            )
        return self._trusted

    def _login(self) -> Login | None:
        """The way to a short-lived token, for a driver that has one (skein_drivers_openapi.login)
        and settings that ask for it."""
        return None

    def _base(self) -> str:
        """The address that requests go to; with a socket, what they say they are for."""
        if connection.socket_of(self.config.base_url):
            return LOCAL
        return str(self.config.base_url).rstrip("/")

    def _address(self, name: str, path: str) -> str:
        """The address of an operation. One with a server of its own is sent there only when
        the binding uses the service's own address, so the token of a private server stays."""
        base = self._base()
        own = self.operations[name].get("server", "") if name else ""
        if own and base == self.server.rstrip("/"):
            base = own.rstrip("/")
        return f"{base}{self.path_prefix if name else ''}{path}"

    def _graphql_address(self) -> str:
        return self._address("", self.graphql_path)

    def _refusal(self, url: httpx.URL) -> str:
        """Why no request may go to this address, or an empty text. It is asked before every
        request, also one that follows a redirect. A driver that limits its hosts overrides it."""
        return ""

    def _barred(self, url: httpx.URL) -> str:
        """`_refusal`, and with a socket nothing that would be for a network address."""
        if connection.socket_of(self.config.base_url) and not same_host(url, httpx.URL(LOCAL)):
            return f"{url.host} is not on the socket of base_url"
        return self._refusal(url)

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        """The header that says who asks, for a request to `url`. A driver with another way in
        overrides it, and tells `secret` about a token that it makes."""
        if self._signed_in is None:
            self._signed_in = self._login()
        if self._signed_in is not None:
            if not same_host(url, httpx.URL(self._base())):
                return {}
            return {"Authorization": f"Bearer {self._signed_in.token(self)}"}
        auth, token = self.config.auth, self.config.token or ""
        if auth == "none":
            return {}
        if not (token.isascii() and token.isprintable()):
            text = "the token holds a character no header may have, such as a line break"
            raise unsent(text, "auth")
        if auth == "basic":
            return {"Authorization": f"Basic {base64.b64encode(token.encode()).decode()}"}
        if auth == "bearer":
            return {"Authorization": f"Bearer {token}"}
        return {auth.partition(":")[2]: token}

    def _headers(self) -> dict[str, str]:
        """The headers of every request, but who asks. A driver where they depend on a setting
        overrides it."""
        return self.headers

    def secret(self, value: str) -> None:
        """Tell the core about a secret that the driver made. The core masks it whole, so it is
        kept for `_clean` too, which cuts a message."""
        if value and value not in self._made:
            self._made = (*self._made, value)
        super().secret(value)

    def _may_repeat(self, method: str, unsafe: bool) -> bool:
        """Whether the call that runs is safe to repeat: the flag of its capability says it, and
        only a request outside of one is judged by its method."""
        if running := current(self):
            return any(capability_flags(type(self), running.capability))
        return bool(flag_of(method)) and not unsafe

    def _once(self, method: str, unsafe: bool = False) -> dict[str, str]:
        """The idempotency key of a change that is not safe to repeat. A step that makes a
        second change gets a second key, the same one when the step runs again."""
        repeatable = bool(flag_of(method)) and not unsafe
        if not (self.idempotency_header and self.once_key) or repeatable:
            return {}
        self._keys_sent += 1
        number = f"-{self._keys_sent}" if self._keys_sent > 1 else ""
        return {self.idempotency_header: f"{self.once_key}{number}"}

    def _send(
        self,
        client: httpx.Client,
        method: str,
        url: str,
        query: values.Pairs,
        headers: Mapping[str, str] | None = None,
        body: Any = None,
        media: str = "",
        unsafe: bool = False,
    ) -> httpx.Response:
        common = {"User-Agent": self.config.user_agent, **self._headers()}
        start = _position(body)
        try:
            who = self._auth(httpx.URL(url))
            sent = httpx.Headers({**common, **who, **self._once(method, unsafe)})
            sent.update(headers or {})  # a name in other capitals is the same header
            if body is not None and media not in ("", "application/json", FORM, MULTIPART):
                sent["Content-Type"] = media
            request = client.build_request(
                method,
                url,
                params=list[tuple[str, Any]](query) or None,
                headers=sent,
                **_content(body, media),
            )
        except (httpx.InvalidURL, TypeError, ValueError, AttributeError) as error:
            text = self._clean(f"{method} {url}: the request cannot be made: {error}")
            raise unsent(text) from None
        if refusal := self._barred(request.url):
            text = self._clean(f"{method} {self._shown(request.url)}: {refusal}")
            raise unsent(text)
        renewed = False
        for _ in range(MAX_REDIRECTS + 2):  # and one for a new token
            shown = f"{method} {self._shown(request.url)}"
            response = self._try(client, request, shown)
            self.usage(method=method, path=self._shown(request.url), status=response.status_code)
            if response.status_code < 300:
                return self._checked_answer(response, url)
            safe = self._may_repeat(method, unsafe)
            signed = self._signed_in if "authorization" in request.headers else None
            if response.status_code == 401 and safe and signed and not renewed:
                renewed = True
                signed.forget()
                try:
                    fresh = self._auth(request.url)
                except DriverError:  # the request went out: say what it was answered
                    raise self._refused(response, shown) from None
                sent.update(fresh)  # a redirect takes it from here
                request.headers.update(fresh)
                if hasattr(body, "read"):  # read to its end: only from its start again
                    if start is None:
                        raise self._refused(response, shown)
                    body.seek(start)
                    request = client.build_request(
                        method, request.url, headers=request.headers, content=body
                    )
                continue
            if response.status_code >= 400:
                raise self._refused(response, shown)
            if self._done(method, response):
                return self._checked_answer(response, url)
            place = response.headers.get("location", "")
            if method not in READ_ONLY or not place:
                there = bare(place) or "no address"
                text = f"{shown}: status {response.status_code}: it is at "
                raise DriverError(
                    self._clean(text, there),
                    kind="invalid_request",
                    data={"status": response.status_code},
                )
            target = self._join(response, place)
            if refusal := self._barred(target):
                raise DriverError(
                    self._clean(f"{shown}: redirected, but ", refusal),
                    kind="invalid_request",
                    data={"status": response.status_code},
                )
            try:  # as the connection will: a label that is empty or too long raises there
                target.raw_host.decode("ascii").encode("idna")
            except UnicodeError:
                text = self._clean(f"{shown}: the service gave an address that is none")
                raise DriverError(text, kind="unavailable") from None
            if not same_host(target, request.url):  # the token stays with the service
                sent = httpx.Headers(common)
            request = client.build_request(method, target, headers=sent)
        raise DriverError(f"{shown}: more than {MAX_REDIRECTS} redirects", kind="unavailable")

    def _checked_answer(self, response: httpx.Response, url: str) -> httpx.Response:
        """Every answer that is good goes through here, before a file of it gets its name."""
        sink = download.SINK.get()
        taken = sink is not None and sink.taken
        if sink is not None and taken:
            head = b""
            if sink.part:
                with sink.part.open("rb") as written:
                    head = written.read(HEAD_BYTES)
        else:
            head = response.content[:HEAD_BYTES]
        self._check_answer(response, head, httpx.URL(url))
        if sink is not None and sink.stop and taken:
            raise download.Saved
        return response

    def _check_answer(self, response: httpx.Response, head: bytes, asked: httpx.URL) -> None:
        """What a driver refuses although the status is good, such as the sign-in page of a
        proxy: raise a DriverError. It holds for data and for files. `head` is the start of
        the content, `asked` the address before any redirect. The content of `response` may
        not be there: a file is not held in memory."""

    def _join(self, response: httpx.Response, address: str) -> httpx.URL:
        """An address that the service gave. The error names neither it nor what is secret."""
        try:
            return response.url.join(address)
        except (httpx.InvalidURL, ValueError):
            shown = self._shown(response.request.url)
            text = self._clean(f"{shown}: the service gave an address that is none")
            raise DriverError(text, kind="unavailable") from None

    def _shown(self, url: httpx.URL) -> str:
        """The path of a request, as messages and the call record say it, without the secret
        of `secret_path`."""
        shown = _path(url)
        if self.secret_path is None:
            return shown
        text, _ = values.normal_path(shown)
        found = self.secret_path.search(text)
        return text[: found.start(1)] + "***" if found else shown

    def _done(self, method: str, response: httpx.Response) -> bool:
        """Whether a redirect is the answer to a request that was done. A service that sends one
        after a change overrides it.

        A redirect to a page of `login_paths` says that the token did not do: the page itself
        would be a success with the wrong content. The content of a file is not judged by where
        it lies."""
        if not self.login_paths or self._a_file or self._saving_by_name():
            return False
        target = self._join(response, response.headers.get("location", ""))
        root = API_PART.sub("", httpx.URL(self._base()).path.rstrip("/"))
        pages = {at + path.rstrip("/") for path in self.login_paths for at in ("", root)}
        if target.path.rstrip("/") in pages:
            shown = f"{method} {self._shown(response.request.url)}"
            status = response.status_code
            text = f"{shown}: status {status}: the service asks to log in: see the token"
            raise DriverError(self._clean(text), kind="auth", data={"status": status})
        return False

    def _try(self, client: httpx.Client, request: httpx.Request, shown: str) -> httpx.Response:
        with logs.quiet(self._logged):
            return self._exchange(client, request, shown)

    def _logged(self, url: object) -> str:
        """An address as the log of the HTTP library says it. A redirect to another host can
        hold a secret in its path that nobody here knows."""
        host = logs.host_of(url)
        if not isinstance(url, httpx.URL) or not same_host(url, httpx.URL(self._base())):
            return host
        return host + self._clean(self._shown(url))

    def _exchange(self, client: httpx.Client, request: httpx.Request, shown: str) -> httpx.Response:
        if (sink := download.SINK.get()) is not None:
            return self._receive(client, request, shown, sink)
        try:
            response = client.send(request, stream=True)
            try:
                self._hold(response, shown)
            finally:
                response.close()
            return response
        except NOT_MADE as error:
            to = connection.socket_of(self.config.base_url) or request.url.host
            said = f"{to}: {error}{connection.hint(error)}"  # a redirect names `to`
            text = self._clean(f"{shown}: cannot connect to ", said)
            raise unsent(text, "unavailable") from None
        except httpx.TimeoutException:
            raise DriverError(f"{shown}: no answer in time", kind="timeout") from None
        except httpx.HTTPError as error:
            text = self._clean(f"{shown}: the connection failed: {error}")
            raise DriverError(text, kind="unavailable") from None

    def _receive(
        self, client: httpx.Client, request: httpx.Request, shown: str, sink: download.Sink
    ) -> httpx.Response:
        """A good answer goes to `sink` piece by piece; any other one is read as it is."""
        request.headers["Accept-Encoding"] = "identity"
        try:
            response = client.send(request, stream=True)
            try:
                if response.status_code == 200:
                    sink.take(response)
                    sink.taken = True
                    self._judge(response, sink)
                else:
                    self._hold(response, shown)
                sink.last = response
                return response
            finally:
                response.close()
        except NOT_MADE as error:
            to = connection.socket_of(self.config.base_url) or request.url.host
            said = f"{to}: {error}{connection.hint(error)}"  # a redirect names `to`
            text = self._clean(f"{shown}: cannot connect to ", said)
            if sink.last is None:
                raise unsent(text, "unavailable") from None
            # the service was asked already, and sent us on
            raise DriverError(text, kind="unavailable") from None
        except httpx.TimeoutException:
            raise DriverError(f"{shown}: no answer in time", kind="timeout") from None
        except (httpx.HTTPError, OSError) as error:
            text = self._clean(f"{shown}: the download failed: {error}")
            raise DriverError(text, kind="unavailable") from None

    def _judge(self, response: httpx.Response, sink: download.Sink) -> None:
        """A service that answers an error with status 200 sets `judges_json`: `_data` then
        says of the file whether it is one."""
        if not (self.judges_json and sink.part):
            return
        kind = response.headers.get("content-type", "").partition(";")[0].strip().lower()
        small = sink.part.stat().st_size <= self.config.max_answer_mb << 20
        if small or not is_json(kind):  # a large one of JSON is a long list, not an error
            with sink.part.open("rb") as written:
                response._content = written.read() if small else written.read(HEAD_BYTES)
            self._data(response)

    # ---- files ----------------------------------------------------------------------------

    def _saving_by_name(self) -> bool:
        """Whether a capability that downloads runs: its file is not taken for a login page."""
        sink = download.SINK.get()
        return sink is not None and sink.by_name

    def _local(self, path: str) -> Path:
        """A path of an argument: a relative one is below the project's folder, an absolute
        one, as a step gives it from `ctx.workdir`, is taken as it is."""
        return Path(self.project_root or Path.cwd(), path)

    def _target(self, to: str) -> Path:
        """The file that a call writes: `_local`, and a relative path stays in the project."""
        target = self._local(to)
        if not Path(to).is_absolute():
            root = Path(self.project_root or Path.cwd()).resolve()
            found = target.resolve()
            if not to or found == root or not found.is_relative_to(root):
                text = f"{to!r} leads out of the project's folder or names none: give a file"
                raise unsent(self._clean(f"{text} below it, or an absolute path"))
        return target

    def _stream(
        self,
        client: httpx.Client,
        method: str,
        url: str,
        take: Callable[[httpx.Response], None],
        query: values.Pairs | None = None,
    ) -> httpx.Response:
        """One request whose good answer `take` reads piece by piece, so that it is never
        held as a whole."""
        token = download.SINK.set(download.Sink(take))
        try:
            return self._send(client, method, url, query or [])
        finally:
            download.SINK.reset(token)

    def _save(
        self,
        client: httpx.Client,
        method: str,
        url: str,
        query: values.Pairs,
        headers: Mapping[str, str] | None,
        target: Path,
        checksum: tuple[str, str, str] | None = None,
    ) -> dict[str, Any]:
        """One request whose answer becomes the file `target`: its path, size and SHA-256.
        `checksum` is the name of one, what it has to be, and what to say when it is not; the
        old file stays until the new one is whole and right."""

        def send() -> None:
            self._send(client, method, url, query, headers)

        return self._to_file(target, checksum, send, by_name=True)

    def _api_download(
        self,
        path: str,
        to: str,
        query: dict[str, Any] | None = None,
        sha256: str | None = None,
    ) -> Any:
        """What `api_get` reads, with all its rules, into the file `to`."""
        target = self._target(to)
        checksum = None
        if sha256 is not None:
            if not re.fullmatch(r"[0-9a-fA-F]{64}", sha256):
                raise unsent("sha256 is a SHA-256: 64 signs of 0-9 and a-f")
            wrong = "the file does not have the SHA-256 given"
            checksum = ("sha256", sha256.lower(), wrong)
        # the first argument of `api_get` says what to read: a path, or for Telegram a method
        first = list(inspect.signature(getattr(self, "api_get")).parameters)[0]  # noqa: B009

        def send() -> None:
            self._answer("api_get", {first: path, "params": query})

        return self._to_file(target, checksum, send, stop=True)

    def _to_file(
        self,
        target: Path,
        checksum: tuple[str, str, str] | None,
        send: Callable[[], None],
        by_name: bool = False,
        stop: bool = False,
    ) -> dict[str, Any]:
        try:
            part, real = download.new_part(target)
        except OSError as error:
            text = self._clean(f"cannot write {target}: {error}")
            raise DriverError(text, kind="invalid_request") from None
        names = ("sha256", checksum[0]) if checksum else ("sha256",)
        got: list[tuple[dict[str, str], int]] = []

        def take(response: httpx.Response) -> None:
            got.append(download.write(response, part, names))

        sink = download.Sink(take, by_name=by_name, stop=stop, part=part)
        token = download.SINK.set(sink)
        try:
            with contextlib.suppress(download.Saved):
                send()
            response = sink.last
            assert response is not None  # `send` raises when nothing was answered
            shown = f"{response.request.method} {self._shown(response.request.url)}"
            if not sink.taken:
                text = f"{shown}: status {response.status_code} is not expected"
                raise DriverError(self._clean(text), kind="unavailable")
            digests, size = got[-1]
            if checksum and digests[checksum[0]] != checksum[1]:
                raise DriverError(self._clean(f"{shown}: {checksum[2]}"), kind="unavailable")
            try:
                download.finish(part, real)
            except OSError as error:
                text = self._clean(f"cannot write {target}: {error}")
                raise DriverError(text, kind="invalid_request") from None
        finally:
            download.SINK.reset(token)
            part.unlink(missing_ok=True)
        return {"path": str(target), "size": size, "sha256": digests["sha256"]}

    def _hold(self, response: httpx.Response, shown: str) -> None:
        """The content of an answer, read into memory as far as `max_answer_mb`."""
        if response.request.method == "HEAD":
            response.read()
            return
        limit = self.config.max_answer_mb << 20
        declared = response.headers.get("content-length", "")
        over = declared.isdigit() and int(declared) > limit
        parts: list[bytes] = []
        size = 0
        for chunk in () if over else response.iter_bytes(download.CHUNK):
            size += len(chunk)
            if size > limit:
                over = True
                break
            parts.append(chunk)
        if over:
            text = f"{shown}: the answer is above max_answer_mb ({self.config.max_answer_mb} MB)"
            if response.request.method == "GET" and hasattr(self, "api_download"):
                text += ": save it with api_download, or raise that setting"
            else:
                text += ": raise that setting"
            raise DriverError(self._clean(text), kind="invalid_request")
        response._content = b"".join(parts)  # what `read()` keeps

    def _refused(self, response: httpx.Response, shown: str) -> DriverError:
        status = response.status_code
        kind = kind_of(status, response.headers)
        try:
            said = message_of(response.json())
        except ValueError:
            said = response.text
        return DriverError(
            self._clean(f"{shown}: status {status}: ", said),
            kind=kind,
            data={"status": status},
            retry_after_s=wait_of(kind, response.headers),
        )

    def _data(self, response: httpx.Response) -> Any:
        """The answer as data: JSON, text, or the bytes of anything else."""
        if response.request.method == "HEAD":
            return {"status": response.status_code, "headers": dict(response.headers)}
        if not response.content:
            return None
        kind = response.headers.get("content-type", "").partition(";")[0].strip().lower()
        if is_json(kind):
            try:
                data = response.json()
                if names := self._secret_names(response):
                    self._keep(data, names)
                return data
            except ValueError:
                shown = self._shown(response.request.url)
                text = f"{shown}: the answer is not the JSON it says it is"
                raise DriverError(text, kind="unavailable") from None
        is_text = kind.startswith("text/") or kind.endswith(("/xml", "+xml", "/yaml", "+yaml"))
        return response.text if is_text else response.content

    def _secret_names(self, response: httpx.Response) -> set[str]:
        """The fields of this answer that are secrets: a name, or `parent.name`. Here they are
        those that `fresh_secrets` names; a service where a path or every answer says it
        overrides this."""
        if not self.fresh_secrets:
            return set()
        base = httpx.URL(self._base()).path.rstrip("/")
        method, path = response.request.method, response.request.url.path[len(base) :]
        found: set[str] = set()
        for key, names in self.fresh_secrets.items():
            if row := self.operations.get(key):
                of, template = row["method"], self.path_prefix + row["path"]
            else:
                of, _, template = key.partition(" ")
            if method == of and fits(template, path):
                found.update(names)
        return found

    def _keep(self, data: Any, names: set[str], parent: str = "") -> None:
        """Tell the core about every secret that an answer holds."""
        if isinstance(data, list):
            for entry in data:
                self._keep(entry, names, parent)
        elif isinstance(data, dict):
            for name, value in data.items():
                if isinstance(value, str) and (name in names or f"{parent}.{name}" in names):
                    if len(value) >= MIN_SECRET and value.strip("*"):
                        self.secret(value)
                else:
                    self._keep(value, names, name)

    def _clean(self, text: str, answer: str = "") -> str:
        """The text on one line, short and without a secret. The core masks too, but it does not
        find the half of a secret that a cut leaves."""
        for secret in filter(None, (self.config.token, *self._made)):
            # stripped too: an error may write the line break at its end in another way
            plain = secret.strip() or secret
            # and as `repr` writes it, with a line break inside it as two characters
            for form in (plain, repr(plain)[1:-1], base64.b64encode(secret.encode()).decode()):
                text, answer = text.replace(form, "***"), answer.replace(form, "***")
        return short(with_answer(text, answer) if answer else without_secrets(text))


def _content(body: Any, media: str) -> dict[str, Any]:
    """The body in its media type. Without one it is JSON."""
    if body is None:
        return {}
    if not media or is_json(media):
        return {"json": body}
    if media == FORM:
        return {"data": body}
    if media == MULTIPART:
        files = {k: v for k, v in body.items() if isinstance(v, bytes | tuple)}
        rest = {k: values.text(v) for k, v in body.items() if k not in files and v is not None}
        # a form without a file is still multipart: a part without a file name
        plain = {k: (None, v) for k, v in rest.items()}
        return {"files": {**plain, **files}}
    text = isinstance(body, io.TextIOBase)  # its length in bytes is not known
    if text or not (isinstance(body, bytes | str) or hasattr(body, "read")):
        raise TypeError(f"a body of {media} is bytes or text")
    return {"content": body}


def _position(body: Any) -> int | None:
    """Where a body that is a file stands, when one can go back there."""
    try:
        return body.tell() if body.seekable() else None
    except (AttributeError, OSError):
        return None


def _path(url: httpx.URL) -> str:
    """The path as it is sent, without the query: that may hold what nobody should read."""
    return url.raw_path.decode("ascii").partition("?")[0]
