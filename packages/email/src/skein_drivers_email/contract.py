"""The contract: send a message. No I/O."""

from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError

from skein_drivers_email import addresses


class Email(Driver):
    """Send email."""

    @capability()
    def send(
        self,
        to: str | list[str],
        subject: str,
        body: str,
        cc: str | list[str] | None = None,
        bcc: str | list[str] | None = None,
        html: str | None = None,
        attachments: list[str] | None = None,
        reply_to: str | None = None,
    ) -> dict[str, str]:
        """Send a message and give its `id`. `attachments` are paths of files. Sending it twice
        delivers it twice."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        """Every address is one address, there is somebody to send to, and the subject is one
        line: a text from outside can add neither a recipient nor a header."""
        if not addresses.many("to", params["to"]):
            raise _refused("to holds no address")
        for name in ("cc", "bcc"):
            addresses.many(name, params[name])
        if params["reply_to"] is not None:
            addresses.one("reply_to", params["reply_to"])
        if len(params["subject"].splitlines()) > 1:
            raise _refused("the subject is one line")
        if isinstance(params["attachments"], str):
            raise _refused("attachments is a list of paths")


def _refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
