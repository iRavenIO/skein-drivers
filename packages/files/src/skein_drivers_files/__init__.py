"""The `files` driver: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text."""

from skein_drivers_files.contract import Files, RowWriter, batched
from skein_drivers_files.local import LocalFiles

SKEIN_INTERFACE = 1
__version__ = "0.3.2"

__all__ = ["Files", "LocalFiles", "RowWriter", "SKEIN_INTERFACE", "__version__", "batched"]
