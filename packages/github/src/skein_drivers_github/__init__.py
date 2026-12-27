"""The github driver, made from the OpenAPI description of the service."""

from skein_drivers_github.driver import GitHubApi, ScriptedGitHub
from skein_drivers_github.generated import GitHub

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = ["SKEIN_INTERFACE", "GitHub", "GitHubApi", "ScriptedGitHub", "__version__"]
