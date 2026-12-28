"""The mattermost driver, written by hand."""

from skein_drivers_mattermost.contract import Mattermost
from skein_drivers_mattermost.driver import MattermostApi, ScriptedMattermost

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Mattermost", "MattermostApi", "ScriptedMattermost", "__version__"]
