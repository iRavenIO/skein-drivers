"""How a GitHub App shows who it is (docs/github.md · A GitHub App). It signs a short token with
its private key, and GitHub gives it a token for one installation in return."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

from skein.sdk.driver import DriverError

from skein_drivers_openapi.login import rs256

EARLY = 60  # GitHub advises this: its clock may be behind ours
LIFE = 540  # below the ten minutes that GitHub allows
SPARE = 300  # a token this near to its end is not used any more


@dataclass(frozen=True)
class Installation:
    """The token of an installation, and when it ends."""

    token: str
    ends: float

    def good(self, now: float) -> bool:
        return now < self.ends - SPARE


def installation(answer: Any) -> Installation:
    """What GitHub answers to the request for a token."""
    try:
        ends = datetime.fromisoformat(answer["expires_at"]).timestamp()
        return Installation(str(answer["token"]), ends)
    except (KeyError, TypeError, ValueError):
        text = "GitHub gave an answer without a token for the installation"
        raise DriverError(text, kind="unavailable", data={"sent": False}) from None


def signed(app_id: str, private_key: str, now: float) -> str:
    """The JSON Web Token of the app: RS256, good for a few minutes."""
    said = {"iat": int(now) - EARLY, "exp": int(now) + LIFE, "iss": app_id}
    return rs256(
        said,
        private_key,
        missing="auth app needs a package that signs: install skein-drivers-github[app]",
        bad="private_key is no RSA key in PEM form, as GitHub gives it",
    )
