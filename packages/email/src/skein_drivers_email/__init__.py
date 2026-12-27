"""The email driver: send a message over SMTP."""

from skein_drivers_email.contract import Email
from skein_drivers_email.smtp import SmtpEmail

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = ["Email", "SKEIN_INTERFACE", "SmtpEmail", "__version__"]
