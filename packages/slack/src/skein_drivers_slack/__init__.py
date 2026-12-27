"""The slack driver: messages, files and channels of Slack."""

from skein_drivers_slack.contract import Slack
from skein_drivers_slack.driver import ScriptedSlack, SlackApi

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "ScriptedSlack", "Slack", "SlackApi", "__version__"]
