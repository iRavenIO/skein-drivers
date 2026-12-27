"""The artifactory driver: files of a JFrog Artifactory server."""

from skein_drivers_artifactory.contract import Artifactory
from skein_drivers_artifactory.driver import ArtifactoryApi, ScriptedArtifactory

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = [
    "SKEIN_INTERFACE",
    "Artifactory",
    "ArtifactoryApi",
    "ScriptedArtifactory",
    "__version__",
]
