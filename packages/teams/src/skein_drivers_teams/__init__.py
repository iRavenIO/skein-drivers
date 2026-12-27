"""The teams driver: messages of Microsoft Teams."""

from skein_drivers_teams.contract import Teams
from skein_drivers_teams.driver import ScriptedTeams, TeamsApi

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "ScriptedTeams", "Teams", "TeamsApi", "__version__"]
