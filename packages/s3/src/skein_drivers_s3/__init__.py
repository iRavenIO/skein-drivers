"""The `files` driver for S3 and compatible stores, and the source plugin for `s3://`."""

from skein_drivers_s3.driver import S3Files, S3TemporaryFiles
from skein_drivers_s3.source import S3Source

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["S3Files", "S3Source", "S3TemporaryFiles", "SKEIN_INTERFACE", "__version__"]
