"""A certificate of one's own, a client certificate and a Unix socket. Every key is made here."""

from __future__ import annotations

import datetime as dt
import ipaddress
import os
import select
import socket
import socketserver
import ssl
import stat
import tempfile
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID
from skein.sdk.driver import DriverError
from test_runtime import config, make

from skein_drivers_openapi import OpenApiConfig

Pair = tuple[x509.Certificate, ec.EllipticCurvePrivateKey]


def certificate(name: str, by: Pair | None = None, hosts: tuple[str, ...] = ()) -> Pair:
    key = ec.generate_private_key(ec.SECP256R1())
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
    now = dt.datetime.now(dt.UTC)
    signer = by[1] if by else key
    built = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(by[0].subject if by else subject)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - dt.timedelta(days=1))
        .not_valid_after(now + dt.timedelta(days=1))
        .add_extension(x509.BasicConstraints(ca=by is None, path_length=None), critical=True)
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()), False)
        .add_extension(
            x509.AuthorityKeyIdentifier.from_issuer_public_key(signer.public_key()), False
        )
        .add_extension(
            x509.KeyUsage(True, False, False, False, False, by is None, by is None, False, False),
            critical=True,
        )
    )
    if by:
        usage = [ExtendedKeyUsageOID.SERVER_AUTH, ExtendedKeyUsageOID.CLIENT_AUTH]
        built = built.add_extension(x509.ExtendedKeyUsage(usage), False)
    if hosts:
        names: list[x509.GeneralName] = []
        for host in hosts:
            if host[0].isdigit():
                names.append(x509.IPAddress(ipaddress.ip_address(host)))
            else:
                names.append(x509.DNSName(host))
        built = built.add_extension(x509.SubjectAlternativeName(names), False)
    return built.sign(signer, hashes.SHA256()), key


def pem(pair: Pair) -> str:
    return pair[0].public_bytes(serialization.Encoding.PEM).decode()


def key_pem(pair: Pair) -> str:
    return (
        pair[1]
        .private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
        .decode()
    )


@dataclass
class Made:
    folder: Path
    ca: Pair
    server: Pair
    client: Pair


@pytest.fixture
def made(tmp_path: Path) -> Made:
    ca = certificate("an authority of our own")
    server = certificate("server", ca, ("localhost", "127.0.0.1", "internal.example"))
    client = certificate("client", ca)
    (tmp_path / "ca.pem").write_text(pem(ca))
    (tmp_path / "client.pem").write_text(pem(client))
    return Made(tmp_path, ca, server, client)


@dataclass
class Web:
    url: str = ""
    paths: list[str] = field(default_factory=list)
    peers: list[bytes | None] = field(default_factory=list)  # the client certificates seen
    redirect: str = ""


def handler(web: Web) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            web.paths.append(self.path)
            peer = getattr(self.connection, "getpeercert", None)
            web.peers.append(peer(binary_form=True) if peer else None)
            self.send_response(302 if web.redirect else 200)
            if web.redirect:
                self.send_header("Location", web.redirect)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, *args: Any) -> None:
            pass

    return Handler


@contextmanager
def running(server: socketserver.BaseServer) -> Iterator[None]:
    thread = threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True)
    thread.start()
    try:
        yield
    finally:
        server.shutdown()
        server.server_close()


@contextmanager
def secure(
    made: Made, client: ssl.VerifyMode = ssl.CERT_NONE, pair: Pair | None = None
) -> Iterator[Web]:
    pair = pair or made.server
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    both = made.folder / f"server-{pair[0].serial_number}.pem"
    both.write_text(pem(pair) + key_pem(pair))
    context.load_cert_chain(both)
    context.verify_mode = client
    context.load_verify_locations(made.folder / "ca.pem")
    web = Web()
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler(web))
    server.handle_error = lambda *args: None  # type: ignore[method-assign]
    server.socket = context.wrap_socket(server.socket, server_side=True)
    web.url = f"https://127.0.0.1:{server.server_port}"
    with running(server):
        yield web


@contextmanager
def local() -> Iterator[Web]:
    with tempfile.TemporaryDirectory(dir="/tmp") as folder:  # a socket's path is short
        path = f"{folder}/s"
        web = Web(url=f"unix://{path}")
        with running(socketserver.ThreadingUnixStreamServer(path, handler(web))):
            yield web


def failure(call: Any) -> DriverError:
    with pytest.raises(DriverError) as error:
        call()
    return error.value


def test_a_certificate_of_ones_own(made: Made) -> None:
    with secure(made) as web:
        error = failure(lambda: make(made.folder, web.url).get_pet("1"))
        assert not web.paths
        # A path relative to the project.
        assert make(made.folder, web.url, ca_file="ca.pem").get_pet("1") == {}
        assert make(made.folder, web.url, ca_file=str(made.folder / "ca.pem")).get_pet("1") == {}
    assert error.kind == "unavailable" and error.data == {"sent": False}
    assert "ca_file" in str(error)


def test_another_host_name_is_refused_with_ca_file_too(made: Made) -> None:
    other = certificate("server", made.ca, ("other.example",))
    with secure(made, pair=other) as web:
        error = failure(lambda: make(made.folder, web.url, ca_file="ca.pem").get_pet("1"))
        assert not web.paths
    assert error.kind == "unavailable" and error.data == {"sent": False}


def test_there_is_no_setting_that_turns_the_check_off() -> None:
    names = set(OpenApiConfig.__dataclass_fields__)
    assert not {name for name in names if "verify" in name or "insecure" in name}


def test_a_ca_file_that_is_not_there(made: Made) -> None:
    pets = make(made.folder, "https://127.0.0.1:9", ca_file="nowhere.pem")
    error = failure(lambda: pets.get_pet("1"))
    assert error.data == {"sent": False} and "nowhere.pem" in str(error)


def test_a_server_that_asks_for_a_client_certificate(made: Made) -> None:
    with secure(made, ssl.CERT_REQUIRED) as web:
        without = make(made.folder, web.url, ca_file="ca.pem")
        assert failure(lambda: without.get_pet("1")).kind == "unavailable"
        given: dict[str, Any] = {"ca_file": "ca.pem", "client_certificate": "client.pem"}
        secret = {"SKEIN_DRIVERS__PETS__CLIENT_KEY": key_pem(made.client)}
        pets = make(made.folder, web.url, environ=secret, **given)
        assert pets.get_pet("1") == {}
        assert web.peers[-1] is not None


def test_a_certificate_and_its_key_in_one_file(made: Made) -> None:
    (made.folder / "both.pem").write_text(pem(made.client) + key_pem(made.client))
    with secure(made, ssl.CERT_REQUIRED) as web:
        pets = make(made.folder, web.url, ca_file="ca.pem", client_certificate="both.pem")
        assert pets.get_pet("1") == {}


@pytest.mark.parametrize("wrong", ["not a key", "OTHER"])
def test_the_key_is_in_no_message(made: Made, wrong: str) -> None:
    if wrong == "OTHER":
        wrong = key_pem(certificate("other", made.ca))
    secret = {"SKEIN_DRIVERS__PETS__CLIENT_KEY": wrong}
    pets = make(made.folder, "https://127.0.0.1:9", environ=secret, client_certificate="client.pem")
    error = failure(lambda: pets.get_pet("1"))
    assert error.data == {"sent": False} and "client_key" in str(error)
    said = f"{error} {error.data}"
    assert not [
        part for part in wrong.splitlines() if part and "-----" not in part and part in said
    ]


def test_an_encrypted_key_asks_nobody_for_its_password(made: Made) -> None:
    locked = made.client[1].private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.BestAvailableEncryption(b"made here"),
    )
    secret = {"SKEIN_DRIVERS__PETS__CLIENT_KEY": locked.decode()}
    pets = make(made.folder, "https://127.0.0.1:9", environ=secret, client_certificate="client.pem")
    assert failure(lambda: pets.get_pet("1")).data == {"sent": False}


@pytest.mark.parametrize("key", ["good", "not a key"])
def test_the_key_file_is_for_its_user_only_and_is_removed(
    made: Made, monkeypatch: pytest.MonkeyPatch, key: str
) -> None:
    seen: list[tuple[str, int]] = []
    unlink = os.unlink

    def look(path: str) -> None:
        seen.append((path, stat.S_IMODE(os.stat(path).st_mode)))
        unlink(path)

    monkeypatch.setattr(os, "unlink", look)
    text = key_pem(made.client) if key == "good" else key
    secret = {"SKEIN_DRIVERS__PETS__CLIENT_KEY": text}
    pets = make(made.folder, "https://127.0.0.1:9", environ=secret, client_certificate="client.pem")
    failure(lambda: pets.get_pet("1"))  # nobody listens, or the key does not load
    [(path, mode)] = seen
    assert mode == 0o600
    assert not os.path.exists(path)


@contextmanager
def proxy() -> Iterator[Web]:
    """A proxy that knows CONNECT; `paths` holds where it was asked to go."""
    web = Web()

    class Tunnel(socketserver.BaseRequestHandler):
        def handle(self) -> None:
            head = b""
            while b"\r\n\r\n" not in head:
                head += self.request.recv(4096)
            target = head.split()[1].decode()
            web.paths.append(target)
            host, port = target.rsplit(":", 1)
            with socket.create_connection((host, int(port))) as far:
                self.request.sendall(b"HTTP/1.1 200 OK\r\n\r\n")
                pair = {self.request: far, far: self.request}
                while ready := select.select(list(pair), [], [], 5)[0]:
                    for one in ready:
                        data = one.recv(4096)
                        if not data:
                            return
                        pair[one].sendall(data)

    server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Tunnel)
    server.daemon_threads = True
    web.url = f"127.0.0.1:{server.server_address[1]}"
    with running(server):
        yield web


@pytest.fixture
def clean_proxies(monkeypatch: pytest.MonkeyPatch) -> pytest.MonkeyPatch:
    for name in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY"):
        monkeypatch.delenv(name, raising=False)
        monkeypatch.delenv(name.lower(), raising=False)
    return monkeypatch


def shows_its_certificate(made: Made, web: Web, url: str) -> None:
    secret = {"SKEIN_DRIVERS__PETS__CLIENT_KEY": key_pem(made.client)}
    given: dict[str, Any] = {"ca_file": "ca.pem", "client_certificate": "client.pem"}
    assert make(made.folder, url, environ=secret, **given).get_pet("1") == {}
    assert web.peers[-1] is not None


@pytest.mark.parametrize("host", ["localhost", "127.0.0.1", "internal.example"])
@pytest.mark.parametrize("with_port", [False, True])
def test_no_proxy_does_not_take_the_certificate_away(
    made: Made, clean_proxies: pytest.MonkeyPatch, host: str, with_port: bool
) -> None:
    found = socket.getaddrinfo

    def here(name: str, *args: Any, **kwargs: Any) -> Any:
        return found("127.0.0.1" if name == "internal.example" else name, *args, **kwargs)

    clean_proxies.setattr(socket, "getaddrinfo", here)
    with secure(made, ssl.CERT_REQUIRED) as web:
        port = web.url.rpartition(":")[2]
        clean_proxies.setenv("HTTPS_PROXY", "http://127.0.0.1:9")  # nobody listens
        clean_proxies.setenv("NO_PROXY", f"{host}:{port}" if with_port else host)
        shows_its_certificate(made, web, f"https://{host}:{port}")


@pytest.mark.parametrize("scheme", ["http://", ""])
def test_the_certificate_through_a_proxy(
    made: Made, clean_proxies: pytest.MonkeyPatch, scheme: str
) -> None:
    with secure(made, ssl.CERT_REQUIRED) as web, proxy() as through:
        clean_proxies.setenv("HTTPS_PROXY", scheme + through.url)
        clean_proxies.setenv("NO_PROXY", "other.example")
        shows_its_certificate(made, web, web.url)
        assert through.paths == [web.url.removeprefix("https://")]


def test_a_key_without_a_certificate_is_a_mistake() -> None:
    with pytest.raises(ValueError, match="client_certificate"):
        config(client_key="k")


def test_the_client_certificate_goes_to_no_other_host(made: Made) -> None:
    given: dict[str, Any] = {"ca_file": "ca.pem", "client_certificate": "client.pem"}
    secret = {"SKEIN_DRIVERS__PETS__CLIENT_KEY": key_pem(made.client)}
    with secure(made, ssl.CERT_OPTIONAL) as other, secure(made, ssl.CERT_OPTIONAL) as own:
        own.redirect = f"{other.url}/elsewhere"
        make(made.folder, own.url, environ=secret, **given).get_pet("1")
    assert own.peers[-1] is not None
    assert other.peers == [None]


def test_a_unix_socket(tmp_path: Path) -> None:
    with local() as web:
        assert make(tmp_path, web.url).get_pet("1") == {}
    assert web.paths == ["/pets/1"]


def test_a_socket_that_nobody_listens_on(tmp_path: Path) -> None:
    error = failure(lambda: make(tmp_path, "unix:///tmp/nothing-here/s").get_pet("1"))
    assert error.kind == "unavailable" and error.data == {"sent": False}
    assert "/tmp/nothing-here/s" in str(error)


@pytest.mark.parametrize(
    "place",
    ["http://example.com/x", "https://localhost/x", "http://localhost:81/x", "//example.com/x"],
)
def test_a_socket_is_not_redirected_to_a_network_address(tmp_path: Path, place: str) -> None:
    with local() as web:
        web.redirect = place
        error = failure(lambda: make(tmp_path, web.url).get_pet("1"))
        assert len(web.paths) == 1
    assert error.kind == "invalid_request"
    assert "socket" in str(error)


@pytest.mark.parametrize("address", ["unix://", "unix:///", "unix://host/s", "unix:///s?a=1"])
def test_an_address_that_is_no_socket(address: str) -> None:
    with pytest.raises(ValueError, match="base_url"):
        config(base_url=address)
