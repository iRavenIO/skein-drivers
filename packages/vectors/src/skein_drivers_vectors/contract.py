"""The contract: what the `vectors` driver can do. No I/O, no dependency."""

from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError

_COLLECTION = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,63}")


@dataclass(frozen=True)
class Hit:
    """One vector that is near the one asked for."""

    id: str
    distance: float  # smaller is nearer
    metadata: dict[str, Any]


class Vectors(Driver):
    """Keep vectors in a file, and find the nearest ones to a vector."""

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        collection = params["collection"]
        if not isinstance(collection, str) or not _COLLECTION.fullmatch(collection):
            raise refuse(
                f"collection {collection!r}: a name is a letter, then letters, digits and _, "
                "64 at most"
            )
        if collection.lower().startswith("sqlite_") or collection.lower().endswith("_vec"):
            raise refuse(
                f"collection {collection!r}: a name cannot start with sqlite_ or end in _vec, "
                "which SQLite and vec1 keep for their own tables"
            )
        if capability in ("upsert", "delete"):
            _check_ids(params["ids"])
        if capability == "upsert":
            _check_rows(params["ids"], params["vectors"], params["metadata"])
        if capability == "query":
            k = params["k"]
            if isinstance(k, bool) or not isinstance(k, int) or k < 1:
                raise refuse(f"k is a whole number of 1 or more, not {k!r}")
            check_vector("the vector", params["vector"])
            for key, value in (params["where"] or {}).items():
                if not (value is None or isinstance(value, str | int | float)):
                    raise refuse(f"where {key}: compare with a text, a number, true, false or null")
                if isinstance(value, int) and not -(2**63) <= value < 2**63:
                    raise refuse(f"where {key}: a whole number has 64 bits at most")
                if isinstance(value, float) and not math.isfinite(value):
                    raise refuse(f"where {key}: {value!r} is not a finite number")

    @capability(idempotent=True)
    def upsert(
        self,
        db: str,
        collection: str,
        ids: list[str],
        vectors: list[list[float]],
        metadata: list[dict[str, Any]] | None = None,
    ) -> None:
        """Put the vectors into a collection of the file `db`, one id each. Both are made when
        they are missing. An id that is there already gets the new vector and metadata."""
        raise NotImplementedError

    @capability(idempotent=True)
    def query(
        self,
        db: str,
        collection: str,
        vector: list[float],
        k: int = 5,
        where: dict[str, Any] | None = None,
    ) -> list[Hit]:
        """The `k` nearest vectors, the nearest first. `where` keeps those whose metadata has
        these values."""
        raise NotImplementedError

    @capability(idempotent=True)
    def delete(self, db: str, collection: str, ids: list[str]) -> None:
        """Take these ids out. An id that is not there is no error."""
        raise NotImplementedError

    @capability(read_only=True)
    def count(self, db: str, collection: str) -> int:
        """How many vectors the collection has."""
        raise NotImplementedError


def refuse(message: str) -> DriverError:
    return DriverError(message, kind="invalid_request")


def check_vector(name: str, vector: Any) -> int:
    """The dimension of the vector."""
    if not isinstance(vector, Sequence) or isinstance(vector, str | bytes) or not vector:
        raise refuse(f"{name} is not a list of numbers")
    for value in vector:
        if isinstance(value, bool) or not isinstance(value, int | float) or not _fits(value):
            raise refuse(f"{name} has {value!r}, which is not a finite number")
    return len(vector)


def _fits(value: float) -> bool:
    """Whether it is a finite number that a float can hold. What is too large for the 32-bit
    float that is stored, vec1 refuses itself."""
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _check_ids(ids: Any) -> None:
    seen = set()
    for given in ids:
        if not isinstance(given, str) or not given:
            raise refuse(f"an id is a text that is not empty, not {given!r}")
        if given in seen:
            raise refuse(f"id {given!r} appears twice")
        seen.add(given)


def _check_rows(ids: Any, vectors: Any, metadata: Any) -> None:
    if len(ids) != len(vectors):
        raise refuse(f"{len(ids)} ids and {len(vectors)} vectors: each id needs one vector")
    if metadata is not None and len(metadata) != len(ids):
        raise refuse(f"{len(ids)} ids and {len(metadata)} metadata: each id needs one object")
    first = None
    for name, vector in zip(ids, vectors, strict=True):
        dimension = check_vector(f"the vector of {name!r}", vector)
        first = first or dimension
        if dimension != first:
            raise refuse(f"the vector of {name!r} has {dimension} numbers, the first has {first}")
    for name, fields in zip(ids, metadata or [], strict=False):
        if not isinstance(fields, Mapping):
            raise refuse(f"the metadata of {name!r} is not an object")
        try:
            json.dumps(fields, allow_nan=False)
        except (TypeError, ValueError) as error:
            raise refuse(f"the metadata of {name!r} is not JSON: {error}") from None
