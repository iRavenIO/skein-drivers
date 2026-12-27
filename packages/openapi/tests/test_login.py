"""A short-lived token: the request for it, its renewal, and where it goes."""

from __future__ import annotations

import base64
import json
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from pets import Asked, PetsApi, Reply, service
from skein import Driver, Skein, capability, setting
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test
from test_connection import Made, certificate, pem, secure

from skein_drivers_openapi import OpenApiConfig, OpenApiDriver, login

SECRET = "made-up-client-secret"
JSON = {"Content-Type": "application/json"}
ENV = {"SKEIN_DRIVERS__PETS__CLIENT_SECRET": SECRET}
ASKING = {"SKEIN_DRIVERS__ASKING__CLIENT_SECRET": SECRET}


class Entra(PetsApi):
    """A driver that logs in with client credentials."""

    authority = ""

    class Config(OpenApiConfig):
        tenant: str = setting("our-tenant", doc="The tenant.")
        client_id: str = setting("our-id", doc="The id.")
        client_secret: str | None = setting(None, secret=True, doc="The secret.")

        def _check_auth(self) -> None:
            login.require(self, "tenant", "client_id", "client_secret")

    def _login(self) -> login.Login:
        config = self.config
        scope = "https://graph.example/.default"
        return login.ClientCredentials(
            config.tenant, config.client_id, config.client_secret, scope, self.authority
        )


@dataclass
class Services:
    """The service that gives tokens, and the one that takes them."""

    api: str
    given: list[Asked]
    asked: list[Asked]


@contextmanager
def services(
    life: int | str = 3600,
    token: Callable[[int], Reply] | None = None,
    api: Callable[[Asked], Reply] | None = None,
) -> Iterator[Services]:
    count = []

    def give(asked: Asked) -> Reply:
        count.append(1)
        if token:
            return token(len(count))
        body = {"access_token": f"token-number-{len(count)}", "expires_in": life}
        return Reply(200, json.dumps(body), JSON)

    def take(asked: Asked) -> Reply:
        return api(asked) if api else Reply(200, "{}", JSON)

    with service(give) as entra, service(take) as web:
        Entra.authority = entra.url
        yield Services(web.url, entra.asked, web.asked)


def make(root: Path, url: str, environ: dict[str, str] | None = None) -> Any:
    settings = {"base_url": url}
    return driver_for_test(Entra, root, settings, ENV if environ is None else environ)


def used(asked: list[Asked]) -> list[str | None]:
    return [one.headers.get("authorization") for one in asked]


def test_the_request_for_a_token_and_its_use(tmp_path: Path) -> None:
    with services() as web:
        pets = make(tmp_path, web.api)
        pets.get_pet("1")
        pets.get_pet("2")
        [one] = web.given
    assert (one.method, one.path) == ("POST", "/our-tenant/oauth2/v2.0/token")
    assert dict(parse_qsl(one.body.decode())) == {
        "grant_type": "client_credentials",
        "client_id": "our-id",
        "client_secret": SECRET,
        "scope": "https://graph.example/.default",
    }
    assert used(web.asked) == ["Bearer token-number-1"] * 2


@pytest.mark.parametrize("life", [3600, "3600"])
def test_it_is_renewed_some_minutes_before_it_ends(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, life: int | str
) -> None:
    now = [1000.0]
    monkeypatch.setattr(login, "clock", lambda: now[0])
    with services(life) as web:
        pets = make(tmp_path, web.api)
        for later in (0, 3600 - 301, 3600 - 299):
            now[0] = 1000.0 + later
            pets.get_pet("1")
    assert used(web.asked) == [
        "Bearer token-number-1",
        "Bearer token-number-1",
        "Bearer token-number-2",
    ]


def refuse_first(asked: Asked) -> Reply:
    good = asked.headers.get("authorization") != "Bearer token-number-1"
    return Reply(200 if good else 401, "{}", JSON)


def test_after_a_401_a_new_token_once_on_a_safe_call(tmp_path: Path) -> None:
    with services(api=refuse_first) as web:
        assert make(tmp_path, web.api).get_pet("1") == {}
    assert used(web.asked) == ["Bearer token-number-1", "Bearer token-number-2"]


def test_a_redirect_after_a_401_carries_the_new_token(tmp_path: Path) -> None:
    def api(asked: Asked) -> Reply:
        if asked.headers["authorization"] == "Bearer token-number-1":
            return Reply(401, "{}", JSON)
        return Reply(200, "{}", JSON) if asked.path == "/again" else moved

    moved = Reply(302, "{}", {"Location": "/again"})
    with services(api=api) as web:
        assert make(tmp_path, web.api).get_pet("1") == {}
    assert used(web.asked)[1:] == ["Bearer token-number-2"] * 2


class Asking(Driver):
    """Capabilities whose flag is not that of their HTTP method."""

    @capability(read_only=True)
    def search(self) -> Any:
        """Read with POST."""
        raise NotImplementedError

    @capability()
    def start(self) -> Any:
        """Change with GET."""
        raise NotImplementedError


class AskingApi(Asking, OpenApiDriver):
    class Config(Entra.Config):
        pass

    _login = Entra._login
    authority = ""

    def _ask(self, method: str) -> Any:
        with self._client() as client:
            return self._data(self._send(client, method, f"{self._base()}/x", []))

    def search(self) -> Any:
        return self._ask("POST")

    def start(self) -> Any:
        return self._ask("GET")


@pytest.mark.parametrize(("name", "times"), [("search", 2), ("start", 1)])
def test_the_flag_of_the_capability_says_whether_a_401_is_tried_again(
    tmp_path: Path, name: str, times: int
) -> None:
    with services(api=refuse_first) as web:
        AskingApi.authority = Entra.authority
        api = driver_for_test(AskingApi, tmp_path, {"base_url": web.api}, ASKING)
        if times == 2:
            assert getattr(api, name)() == {}
        else:
            with pytest.raises(DriverError):
                getattr(api, name)()
        assert len(web.asked) == times


def test_a_login_with_an_unknown_certificate_names_ca_file(tmp_path: Path) -> None:
    ca = certificate("an authority of our own")
    server = certificate("server", ca, ("127.0.0.1",))
    (tmp_path / "ca.pem").write_text(pem(ca))
    with secure(Made(tmp_path, ca, server, server)) as web:
        pets = make(tmp_path, "https://pets.example")
        Entra.authority = web.url
        with pytest.raises(DriverError, match="ca_file") as error:
            pets.get_pet("1")
        assert not web.paths
    assert error.value.data == {"sent": False}


def test_only_once(tmp_path: Path) -> None:
    with services(api=lambda asked: Reply(401, "{}", JSON)) as web:
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.api).get_pet("1")
        assert len(web.asked) == 2
    assert error.value.kind == "auth" and "sent" not in error.value.data


def test_not_on_a_call_that_is_not_safe_to_repeat(tmp_path: Path) -> None:
    with services(api=refuse_first) as web:
        with pytest.raises(DriverError):
            make(tmp_path, web.api).api_post("/pets", body={})
        assert len(web.asked) == 1


def test_a_renewal_that_fails_after_a_401_does_not_say_that_nothing_was_sent(
    tmp_path: Path,
) -> None:
    def second(number: int) -> Reply:
        body = json.dumps({"access_token": "token-number-1", "expires_in": 3600})
        return Reply(200, body, JSON) if number == 1 else Reply(503, "{}", JSON)

    with services(token=second, api=refuse_first) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.api).get_pet("1")
    assert error.value.data == {"status": 401}


@pytest.mark.parametrize(
    ("status", "kind"),
    [(400, "auth"), (401, "auth"), (403, "auth"), (429, "rate_limit"), (503, "unavailable")]
    + [(302, "unavailable"), (200, "unavailable")],
)
def test_a_refusal_of_the_token(tmp_path: Path, status: int, kind: str) -> None:
    said = {"error": "invalid_client", "error_description": f"wrong secret {SECRET}"}

    def no(number: int) -> Reply:
        return Reply(status, json.dumps(said), JSON | {"Location": "http://example.com/"})

    with services(token=no) as web:
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.api).get_pet("1")
        assert not web.asked
    assert error.value.kind == kind
    assert error.value.data == {"sent": False}
    assert SECRET not in str(error.value)


def test_no_answer_for_a_token(tmp_path: Path) -> None:
    with services() as web:
        pets = make(tmp_path, web.api)
    Entra.authority = "http://127.0.0.1:9"
    with pytest.raises(DriverError) as error:
        pets.get_pet("1")
    assert (error.value.kind, error.value.data) == ("unavailable", {"sent": False})


def test_the_token_goes_to_the_host_of_base_url_only(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, "{}", JSON)) as other:

        def away(asked: Asked) -> Reply:
            return Reply(302, "{}", {"Location": f"{other.url}/x"})

        with services(api=away) as web:
            make(tmp_path, web.api).get_pet("1")
    assert used(web.asked) == ["Bearer token-number-1"]
    assert used(other.asked) == [None]


def test_a_missing_secret_is_named(tmp_path: Path) -> None:
    with pytest.raises(Exception, match="client_secret"):
        make(tmp_path, "https://pets.example", environ={}).get_pet("1")


@pytest.mark.parametrize("tenant", ["a/b", "..", "a?b", "a#b", ""])
def test_a_tenant_cannot_change_the_address(tenant: str) -> None:
    with pytest.raises(DriverError):
        login.ClientCredentials(tenant, "id", SECRET, "scope").address()


# ---- the service account of Google --------------------------------------------------------


@pytest.fixture(scope="module")
def private() -> tuple[rsa.RSAPrivateKey, str]:
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    return key, pem.decode()


def account(pem: str, **other: Any) -> str:
    found = {
        "client_email": "robot@project.example",
        "private_key": pem,
        "token_uri": login.GOOGLE,
    }
    return json.dumps(found | other)


def _read(part: str) -> Any:
    return base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))


def test_the_signed_request_of_a_service_account(
    tmp_path: Path, private: tuple[rsa.RSAPrivateKey, str]
) -> None:
    with services() as web:
        address = f"{Entra.authority}/token"

        class Google(PetsApi):
            def _login(self) -> login.Login:
                key = account(private[1], token_uri=address)
                return login.ServiceAccount(key, ["read", "write"], at=address)

        settings = {"base_url": web.api, "auth": "none"}
        driver_for_test(Google, tmp_path, settings).get_pet("1")
        [one] = web.given
    form = dict(parse_qsl(one.body.decode()))
    assert form["grant_type"] == "urn:ietf:params:oauth:grant-type:jwt-bearer"
    header, claims, signature = form["assertion"].split(".")
    private[0].public_key().verify(
        _read(signature), f"{header}.{claims}".encode(), padding.PKCS1v15(), hashes.SHA256()
    )
    said = json.loads(_read(claims))
    assert said["exp"] - said["iat"] == 3600
    assert {k: said[k] for k in ("iss", "scope", "aud")} == {
        "iss": "robot@project.example",
        "scope": "read write",
        "aud": address,
    }
    assert used(web.asked) == ["Bearer token-number-1"]


@pytest.mark.parametrize(
    "address",
    [
        "https://evil.example/token",
        "https://oauth2.googleapis.com.evil.example/token",
        "https://oauth2.googleapis.com@evil.example/token",
        "http://oauth2.googleapis.com/token",
    ],
)
def test_a_key_that_names_another_address_is_refused(
    private: tuple[rsa.RSAPrivateKey, str], address: str
) -> None:
    way = login.ServiceAccount(account(private[1], token_uri=address), ["read"])
    with pytest.raises(DriverError, match="token_uri") as error:
        way.form()
    assert error.value.data == {"sent": False}


@pytest.mark.parametrize(
    ("key", "named"),
    [
        ("not json HIDDEN", "JSON"),
        ('["HIDDEN"]', "JSON"),
        ('{"private_key": "HIDDEN", "token_uri": "x"}', "client_email"),
        ('{"client_email": "HIDDEN"}', "private_key, token_uri"),
        (account("HIDDEN"), "private_key"),
    ],
)
def test_a_key_that_cannot_be_used(key: str, named: str) -> None:
    with pytest.raises(DriverError, match=named) as error:
        login.ServiceAccount(key, ["read"]).form()
    assert error.value.kind == "auth"
    assert "HIDDEN" not in f"{error.value} {error.value.data}"


# ---- in a real job ------------------------------------------------------------------------


def test_the_token_is_masked_in_a_job(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    token = "short-lived-4711-token"

    def echo(asked: Asked) -> Reply:
        sent = asked.headers["authorization"]
        status = 404 if asked.path.endswith("2") else 200
        return Reply(status, json.dumps({"message": f"you sent {sent}"}), JSON)

    body = json.dumps({"access_token": token, "expires_in": 3600})
    for name, value in ENV.items():
        monkeypatch.setenv(name, value)
    for folder in ("steps", "flows", "drivers"):
        (tmp_path / folder).mkdir()
    (tmp_path / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.pets]\nuse = "drivers.own:Own"\n'
    )
    (tmp_path / "steps" / "pets_steps.py").write_text(
        "from skein import Result, given\n\n\n"
        '@given("the pets", drivers={"pets": ["get_pet"]})\n'
        "def pets(ctx):\n"
        '    """Show what was sent."""\n'
        '    said = ctx.drivers.pets.get_pet("1")["message"]\n'
        "    print(said)\n"
        "    ctx.log.info(said)\n"
        '    ctx.drivers.pets.get_pet("2")\n'
        "    return Result(0)\n"
    )
    flow = tmp_path / "flows" / "pet.skein"
    flow.write_text("FLOW: Pet\n\n  SCENARIO: Main\n    GIVEN the pets\n")
    with services(token=lambda number: Reply(200, body, JSON), api=echo) as web:
        (tmp_path / "drivers" / "own.py").write_text(
            "from test_login import Entra\n\n\n"
            f"class Own(Entra):\n    authority = {Entra.authority!r}\n\n"
            "    class Config(Entra.Config):\n        pass\n"
        )
        (tmp_path / "config" / "drivers").mkdir(parents=True)
        (tmp_path / "config" / "drivers" / "pets.yaml").write_text(f"base_url: {web.api}\n")
        logs = {"services.log.dir": str(tmp_path / "logs")}
        project = Skein(tmp_path, runs=tmp_path / "runs", settings=logs)
        run = project.run(flow, {}, executor="inline")
    assert used(web.asked) == [f"Bearer {token}"] * 2
    assert run.status == "failed"
    written = [p for p in [*(tmp_path / "runs").rglob("*"), *(tmp_path / "logs").rglob("*")]]
    everything = run.explain() + "".join(
        p.read_text(errors="replace") for p in written if p.is_file()
    )
    assert "you sent Bearer" in everything and "status 404" in everything
    assert token not in everything and SECRET not in everything
