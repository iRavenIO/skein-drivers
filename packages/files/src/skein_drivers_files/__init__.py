"""The `files` driver: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text."""

from skein_drivers_files.contract import Files, RowWriter, batched
from skein_drivers_files.local import LocalFiles

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Files", "LocalFiles", "RowWriter", "SKEIN_INTERFACE", "__version__", "batched"]
