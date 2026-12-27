"""The `vectors` driver: vectors in a SQLite file, and the nearest ones to a vector."""

from skein_drivers_vectors.contract import Hit, Vectors
from skein_drivers_vectors.sqlite import SqliteVectors

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["Hit", "SKEIN_INTERFACE", "SqliteVectors", "Vectors", "__version__"]
