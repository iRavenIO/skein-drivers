"""Short-lived tokens: client credentials of Microsoft and a service account of Google
(docs/openapi.md). The token lives in the driver object, never in the store."""

from __future__ import annotations

import base64
import json
import re
import threading
import time
from collections.abc import Sequence
from typing import TYPE_CHECKING, Any

import httpx2 as httpx
from skein.sdk.driver import DriverError

from skein_drivers_openapi import connection
from skein_drivers_openapi.errors import unsent

if TYPE_CHECKING:
    from skein_drivers_openapi.driver import OpenApiDriver

MICROSOFT = "https://login.microsoftonline.com"
GOOGLE = "https://oauth2.googleapis.com/token"
SPARE = 300  # seconds: a token this near to its end is not used any more
clock = time.time


def require(config: Any, *names: str) -> None:
    """For `_check_auth`: says which setting of a way in is missing."""
    missing = [name for name in names if not getattr(config, name)]
    if missing:
        raise ValueError(f"the login needs {', '.join(missing)}: set it in the settings")


class Login:
    """A way in that gives a token for a while. A subclass says where and with what."""

    def __init__(self) -> None:
        self._token = ""
        self._ends = 0.0
        self._lock = threading.Lock()

    def address(self) -> str:
        raise NotImplementedError

    def form(self) -> dict[str, str]:
        """What is sent for a token."""
        raise NotImplementedError

    def secrets(self) -> Sequence[str]:
        """What no message may hold."""
        return ()

    def forget(self) -> None:
        with self._lock:
            self._token = ""

    def token(self, driver: OpenApiDriver) -> str:
        """A token that is good for some minutes. A new one is told to `secret` first."""
        with self._lock:
            if not self._token or clock() >= self._ends:
                self._fetch(driver)
            return self._token

    def _fetch(self, driver: OpenApiDriver) -> None:
        address, form = self.address(), self.form()
        for value in (*self.secrets(), form.get("assertion", "")):
            driver.secret(value)
        where = f"the login at {httpx.URL(address).host}"
        started = clock()
        try:
            with driver._login_client(address) as client:
                agent = {"User-Agent": driver.config.user_agent}
                response = client.post(address, data=form, headers=agent)
        except (httpx.HTTPError, httpx.InvalidURL) as error:
            text = f"{where}: no answer: {error}{connection.hint(error)}"
            raise unsent(driver._clean(text), "unavailable") from None
        try:
            answer = response.json()
        except ValueError:
            answer = None
        answer = answer if isinstance(answer, dict) else {}
        status = response.status_code
        if status >= 300:
            kind = "auth" if 400 <= status < 500 else "unavailable"
            kind = "rate_limit" if status == 429 else "unavailable" if status == 408 else kind
            said = " ".join(str(answer.get(k) or "") for k in ("error", "error_description"))
            # Masked before it is cut, so no half of a secret stays.
            raise unsent(driver._clean(f"{where}: status {status}: {said}"), kind)
        try:
            token, life = answer["access_token"], float(answer["expires_in"])
            if not (isinstance(token, str) and token.isascii() and token.isprintable() and token):
                raise ValueError
        except (KeyError, TypeError, ValueError):
            raise unsent(f"{where}: the answer holds no token", "unavailable") from None
        driver.secret(token)
        self._token = token
        self._ends = started + life - min(SPARE, life / 2)


class ClientCredentials(Login):
    """Microsoft Entra: an app shows its secret."""

    def __init__(
        self,
        tenant: str,
        client_id: str,
        client_secret: str,
        scope: str,
        authority: str = MICROSOFT,
    ) -> None:
        super().__init__()
        self.tenant, self.client_id, self.scope = tenant, client_id, scope
        self._secret, self.authority = client_secret, authority

    def address(self) -> str:
        if not re.fullmatch(r"[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*", self.tenant):
            raise unsent("tenant is the id or the domain of a tenant, and nothing else", "auth")
        return f"{self.authority}/{self.tenant}/oauth2/v2.0/token"

    def form(self) -> dict[str, str]:
        return {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self._secret,
            "scope": self.scope,
        }

    def secrets(self) -> Sequence[str]:
        return (self._secret,)


class ServiceAccount(Login):
    """Google: a key file signs who asks. `at` is the only address that gets the text."""

    def __init__(
        self, key: str, scopes: Sequence[str], subject: str = "", at: str = GOOGLE
    ) -> None:
        super().__init__()
        self._key, self.scopes, self.subject, self.at = key, scopes, subject, at

    def address(self) -> str:
        return self.at

    def secrets(self) -> Sequence[str]:
        return (self._key, str(self._read().get("private_key") or ""))

    def _read(self) -> dict[str, Any]:
        try:
            found = json.loads(self._key)
        except ValueError:
            found = None
        # Nothing of the key goes into a message.
        if not isinstance(found, dict):
            raise unsent("key is not the JSON of a service account", "auth")
        needed = ("client_email", "private_key", "token_uri")
        if missing := [n for n in needed if not isinstance(found.get(n), str) or not found[n]]:
            raise unsent(f"key lacks {', '.join(missing)}", "auth")
        return found

    def form(self) -> dict[str, str]:
        key = self._read()
        if key["token_uri"] != self.at:
            text = f"the token_uri of key is not {self.at}: nothing is sent to another address"
            raise unsent(text, "auth")
        now = int(clock())
        claims = {"iss": key["client_email"], "scope": " ".join(self.scopes), "aud": self.at}
        claims |= {"iat": now, "exp": now + 3600}
        claims |= {"sub": self.subject} if self.subject else {}
        signed = rs256(
            claims,
            key["private_key"],
            missing="a service account needs a package that signs: "
            "install skein-drivers-openapi[sign]",
            bad="the private_key of key is no RSA key in PEM form",
        )
        return {"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": signed}


def rs256(claims: dict[str, Any], private_key: str, *, missing: str, bad: str) -> str:
    """A JSON Web Token signed with RSA. `missing` and `bad` are what the caller says when the
    signing package is not installed, or the key is none."""
    try:
        from cryptography.exceptions import UnsupportedAlgorithm
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import padding, rsa
    except ImportError:
        raise unsent(missing) from None
    try:
        key = serialization.load_pem_private_key(private_key.encode(), password=None)
    except (ValueError, TypeError, UnsupportedAlgorithm):
        key = None
    if not isinstance(key, rsa.RSAPrivateKey):
        # Nothing of the key, and nothing the library says about it, goes into the message.
        raise DriverError(bad, kind="auth", data={"sent": False})
    text = f"{_part({'alg': 'RS256', 'typ': 'JWT'})}.{_part(claims)}"
    signature = key.sign(text.encode(), padding.PKCS1v15(), hashes.SHA256())
    return f"{text}.{_base64(signature)}"


def _part(said: dict[str, Any]) -> str:
    return _base64(json.dumps(said, separators=(",", ":")).encode())


def _base64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode().rstrip("=")
