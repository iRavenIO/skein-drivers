"""The connection of a driver: certificates of one's own and Unix sockets (docs/openapi.md).

No setting turns the check of a server's certificate off."""

from __future__ import annotations

import os
import ssl
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.request import getproxies, proxy_bypass

import httpx2 as httpx

from skein_drivers_openapi import logs
from skein_drivers_openapi.errors import unsent

LOCAL = "http://localhost"  # what a request to a socket says it is for


def socket_of(base_url: str) -> str:
    """The path of `unix:///path`, or an empty text."""
    return base_url.removeprefix("unix://") if base_url.startswith("unix://") else ""


def hint(error: BaseException) -> str:
    """What to add to the message about a connection that was not made."""
    if not refused(error):
        return ""
    return "; if an authority of your own signed the certificate, name it in ca_file"


def same_host(one: httpx.URL, other: httpx.URL) -> bool:
    ports = {"http": 80, "https": 443}
    a, b = ((u.scheme, u.host, u.port or ports.get(u.scheme)) for u in (one, other))
    return a == b


def possible_host(url: httpx.URL) -> bool:
    """Whether a connection can take the host: a label that is empty or too long raises there."""
    try:
        url.raw_host.decode("ascii").encode("idna")
    except UnicodeError:
        return False
    return True


def refused(error: BaseException | None) -> bool:
    """Whether the certificate of the server did not pass the check. The words differ with the
    system, so the class of the error says it."""
    while error is not None and not isinstance(error, ssl.SSLCertVerificationError):
        error = error.__cause__ or error.__context__
    return error is not None


@dataclass(frozen=True)
class Trust:
    """What is read from the files, once for a driver."""

    others: ssl.SSLContext | bool  # for every host
    own: ssl.SSLContext | None  # for the host of `base_url`: with the client certificate


def trust(ca_file: str | None, certificate: str | None, key: str | None, root: Path) -> Trust:
    others: ssl.SSLContext | bool = _context(ca_file, root) if ca_file else True
    if not certificate:
        return Trust(others, None)
    own = _context(ca_file, root)
    _load_client(own, root / certificate, key)
    return Trust(others, own)


def _context(ca_file: str | None, root: Path) -> ssl.SSLContext:
    """The public authorities, and those of `ca_file` beside them."""
    context = httpx.create_ssl_context()
    if ca_file:
        try:
            context.load_verify_locations(cafile=str(root / ca_file))
        except (OSError, ValueError) as error:
            raise unsent(f"ca_file {ca_file} cannot be used: {_why(error)}") from None
    return context


def _load_client(context: ssl.SSLContext, certificate: Path, key: str | None) -> None:
    """The library takes a key only from a file. It is one that only this user can read, and it
    is removed at once."""
    name = ""
    try:
        if key:
            handle, name = tempfile.mkstemp(prefix="skein-key-")
            with os.fdopen(handle, "w", encoding="utf-8") as stream:
                stream.write(key)
        # The empty password: a locked key is an error, and nobody is asked at a terminal.
        context.load_cert_chain(certificate, name or None, password=lambda: "")
    except (OSError, ValueError) as error:
        text = f"client_certificate {certificate.name} with client_key cannot be used"
        raise unsent(f"{text}: {_why(error)}") from None
    finally:
        if name:
            os.unlink(name)


def _why(error: Exception) -> str:
    """The reason without the name of a file that the driver made."""
    return str(getattr(error, "strerror", None) or type(error).__name__)


class _Quiet(httpx.Client):
    """A client whose requests are logged without their whole address."""

    def send(self, request: httpx.Request, **given: Any) -> httpx.Response:
        with logs.quiet():
            return super().send(request, **given)


class _Client(_Quiet):
    """A client with a certificate, which goes to the scheme, host and port of `base_url` and to
    nothing else. It chooses before the patterns of the proxy variables do: `NO_PROXY` makes some
    that rank above a mount."""

    def __init__(self, base: httpx.URL, own: ssl.SSLContext, **given: Any) -> None:
        super().__init__(**given)
        self._base = base
        self._own = httpx.HTTPTransport(verify=own, proxy=_proxy_for(base))

    def _transport_for_url(self, url: httpx.URL) -> httpx.BaseTransport:
        return self._own if same_host(url, self._base) else super()._transport_for_url(url)

    def close(self) -> None:
        super().close()
        self._own.close()

    def __exit__(self, *found: Any) -> None:
        super().__exit__(*found)
        self._own.close()


def _proxy_for(url: httpx.URL) -> str | None:
    """The proxy that the variables name for this address, read as httpx reads them."""
    port = url.port or {"http": 80, "https": 443}.get(url.scheme)
    host = f"[{url.host}]" if ":" in url.host else url.host
    if proxy_bypass(f"{host}:{port}"):
        return None
    found = getproxies()
    proxy = found.get(url.scheme) or found.get("all")
    if not proxy:
        return None
    return proxy if "://" in proxy else f"http://{proxy}"


def client(base_url: str, timeout: float, trusted: Trust) -> httpx.Client:
    given: dict[str, Any] = {"timeout": timeout, "follow_redirects": False}
    if path := socket_of(base_url):
        # With a transport of its own the client takes no proxy: every request is for the socket.
        return _Quiet(transport=httpx.HTTPTransport(uds=path), **given)
    if trusted.others is not True:
        given["verify"] = trusted.others
    if trusted.own is None:
        return _Quiet(**given)
    return _Client(httpx.URL(base_url), trusted.own, **given)
