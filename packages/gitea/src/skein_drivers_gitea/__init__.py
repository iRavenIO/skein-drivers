"""The gitea driver, made from the OpenAPI description of the service."""

from skein_drivers_gitea.driver import GiteaApi, ScriptedGitea
from skein_drivers_gitea.generated import Gitea

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Gitea", "GiteaApi", "ScriptedGitea", "__version__"]
