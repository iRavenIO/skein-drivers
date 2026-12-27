"""The bitbucket driver, made from the OpenAPI description of the service."""

from skein_drivers_bitbucket.driver import BitbucketApi, ScriptedBitbucket
from skein_drivers_bitbucket.generated import Bitbucket

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "Bitbucket", "BitbucketApi", "ScriptedBitbucket", "__version__"]
