"""`SqliteVectors`: vectors in a SQLite file, with SQLite's extension vec1 (docs/vectors.md)."""

from __future__ import annotations

import array
import contextlib
import json
import math
import re
import sqlite3
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_vectors.contract import Hit, Vectors, check_vector, refuse

INDEXES = ("flat", "ann")
METRICS = {"cosine": "cos", "l2": "l2"}  # ours -> vec1's
QUANTIZERS = ("none", "pq", "opq", "bq")
MIN_TRAINING = 512  # vec1 refuses to train on fewer vectors
MAX_K = 2**25  # vec1's largest K
WAIT_S = 30.0  # for another writer of the same file
BUSY = (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED)
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")


@dataclass(frozen=True)
class Collection:
    """What the file knows about a collection."""

    dimension: int
    metric: str
    trained: bool


class SqliteVectors(Vectors):
    """A SQLite file on the disk of the machine the job runs on."""

    class Config(Settings):
        """The settings (docs/vectors.md · Settings)."""

        metric: str = setting("cosine", doc="How far two vectors are apart: cosine or l2.")
        overfetch: int = setting(
            4, doc="With `where`, or a compressed index: fetch this many times k, then choose."
        )
        index: str = setting("flat", doc="flat: exact. ann: approximate, for many vectors.")
        nbucket: int = setting(64, doc="ann: the number of buckets.")
        quantizer: str = setting("opq", doc="ann: how to compress: none, pq, opq or bq.")
        codesize: int = setting(0, doc="ann: bytes of a compressed vector. 0: vec1 decides.")
        nprobe: float = setting(
            0.05, doc="ann: the buckets a query reads: a share below 1, a number from 1."
        )
        extension_path: str = setting("", doc="A vec1 library built elsewhere.")

        def __post_init__(self) -> None:
            for name, value, known in (
                ("metric", self.metric, tuple(METRICS)),
                ("index", self.index, INDEXES),
                ("quantizer", self.quantizer, QUANTIZERS),
            ):
                if value not in known:
                    raise ValueError(f"{name} is one of {', '.join(known)}, not {value!r}")
            if self.overfetch < 1:
                raise ValueError("overfetch is 1 or more")
            if self.nbucket != 0 and not 2 <= self.nbucket <= 65536:
                raise ValueError("nbucket is 0 or 2 to 65536")
            if not 0 <= self.codesize <= 256:
                raise ValueError("codesize is 0 to 256")
            if not self.nprobe > 0:
                raise ValueError("nprobe is more than 0")

    config: Config  # the core sets it before a capability runs

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        """The contract's checks, and the vectors against the collection in the file."""
        super().precheck(capability, params)
        given: list[list[float]] = []
        if capability == "query":
            given = [params["vector"]]
        elif capability == "upsert":
            given = params["vectors"]
        if not given:
            return
        if self.config.metric == "cosine" and not all(any(array.array("f", v)) for v in given):
            raise refuse("a vector of zeros has no direction: the metric cosine cannot use it")
        if not self._resolve(params["db"]).is_file():
            return
        with self._open(params["db"], write=False) as connection:
            known = self._collection(connection, params["collection"])
        dimension = check_vector("the vector", given[0])
        if known is not None and known.dimension != dimension:
            raise refuse(
                f"collection {params['collection']} has vectors of {known.dimension} numbers, "
                f"not {dimension}"
            )
        if known is not None and known.metric != self.config.metric:
            raise refuse(
                f"collection {params['collection']} was made with the metric {known.metric}, "
                f"not {self.config.metric}"
            )

    # ---- the capabilities -----------------------------------------------------------------

    def upsert(
        self,
        db: str,
        collection: str,
        ids: list[str],
        vectors: list[list[float]],
        metadata: list[dict[str, Any]] | None = None,
    ) -> None:
        if not ids:
            return
        rows = zip(ids, vectors, metadata or [{} for _ in ids], strict=True)
        with self._open(db, write=True) as connection:
            known = self._collection(connection, collection)
            if known is None:
                known = self._create(connection, collection, len(vectors[0]))
            if known.dimension != len(vectors[0]):  # another job made it after the precheck
                raise refuse(f"collection {collection} has vectors of {known.dimension} numbers")
            if known.metric != self.config.metric:
                raise refuse(
                    f"collection {collection} was made with the metric {known.metric}, "
                    f"not {self.config.metric}"
                )
            for name, vector, fields in rows:
                [number] = connection.execute(
                    f"INSERT INTO {collection}_meta(id, metadata) VALUES (?, ?) "
                    "ON CONFLICT(id) DO UPDATE SET metadata = excluded.metadata RETURNING number",
                    (name, json.dumps(fields, ensure_ascii=False)),
                ).fetchone()
                connection.execute(f"DELETE FROM {collection}_vec WHERE rowid = ?", (number,))
                connection.execute(
                    f"INSERT INTO {collection}_vec(rowid, vector) VALUES (?, ?)",
                    (number, _blob(vector)),
                )
            if self.config.index == "ann" and not known.trained:
                self._train(connection, collection)
        self._debug("upsert", collection, vectors=len(ids))

    def query(
        self,
        db: str,
        collection: str,
        vector: list[float],
        k: int = 5,
        where: dict[str, Any] | None = None,
    ) -> list[Hit]:
        with self._open(db, write=False) as connection:
            known = self._known(connection, db, collection)
            # a compressed index gives rough distances: fetch more and sort by the real ones
            fetch = k * self.config.overfetch if where or known.trained else k
            options = json.dumps({"K": min(fetch, MAX_K), "nprobe": self.config.nprobe})
            conditions, values = _conditions(where or {})
            found = connection.execute(
                f"WITH near(number, vector) AS MATERIALIZED "
                f"(SELECT rowid, vector FROM {collection}_vec(?, ?)) "
                f"SELECT m.id, vec1_{METRICS[known.metric]}_distance(?, near.vector) AS distance, "
                f"m.metadata FROM near JOIN {collection}_meta m ON m.number = near.number "
                f"WHERE {conditions} ORDER BY distance, m.number LIMIT ?",
                (_blob(vector), options, _blob(vector), *values, k),
            ).fetchall()
            total = self._count(connection, collection) if len(found) < k else 0
        self._warn_if_short(collection, k, len(found), total, fetch, known.trained, bool(where))
        self._debug("query", collection, k=k, hits=len(found))
        root = known.metric == "l2"  # vec1 gives the square of the distance
        return [
            Hit(name, math.sqrt(distance) if root else max(distance, 0.0), json.loads(fields))
            for name, distance, fields in found
        ]

    def _warn_if_short(
        self,
        collection: str,
        k: int,
        found: int,
        total: int,
        fetch: int,
        trained: bool,
        filtered: bool,
    ) -> None:
        """Say which setting finds more, when the collection has more than the hits."""
        if self.log is None or total <= found:
            return
        settings: dict[str, Any] = {}
        if filtered and total > fetch:  # the filter saw a part of the collection only
            settings["overfetch"] = self.config.overfetch
        if trained:  # an index reads some of its buckets only
            settings["nprobe"] = self.config.nprobe
        if settings:  # else every vector was compared
            self.log.warning(
                f"fewer hits than asked: raise the setting {' or '.join(settings)}",
                collection=collection,
                k=k,
                found=found,
                **settings,
            )

    def delete(self, db: str, collection: str, ids: list[str]) -> None:
        with self._open(db, write=True, make=False) as connection:
            self._known(connection, db, collection)
            for name in ids:
                row = connection.execute(
                    f"DELETE FROM {collection}_meta WHERE id = ? RETURNING number", (name,)
                ).fetchone()
                if row is not None:
                    connection.execute(f"DELETE FROM {collection}_vec WHERE rowid = ?", row)
        self._debug("delete", collection, ids=len(ids))

    def count(self, db: str, collection: str) -> int:
        with self._open(db, write=False) as connection:
            self._known(connection, db, collection)
            return self._count(connection, collection)

    # ---- the collections ------------------------------------------------------------------

    @staticmethod
    def _count(connection: sqlite3.Connection, collection: str) -> int:
        [count] = connection.execute(f"SELECT count(*) FROM {collection}_meta").fetchone()
        return int(count)

    @staticmethod
    def _collection(connection: sqlite3.Connection, name: str) -> Collection | None:
        tables = "SELECT 1 FROM sqlite_schema WHERE name = 'skein_collections'"
        if connection.execute(tables).fetchone() is None:
            return None
        row = connection.execute(
            "SELECT dimension, metric, trained FROM skein_collections WHERE name = ?", (name,)
        ).fetchone()
        return None if row is None else Collection(row[0], row[1], bool(row[2]))

    def _known(self, connection: sqlite3.Connection, db: str, name: str) -> Collection:
        known = self._collection(connection, name)
        if known is None:
            raise refuse(f"{db} has no collection {name}")
        return known

    def _create(
        self, connection: sqlite3.Connection, collection: str, dimension: int
    ) -> Collection:
        metric = self.config.metric
        connection.execute(
            "CREATE TABLE IF NOT EXISTS skein_collections(name TEXT PRIMARY KEY COLLATE NOCASE, "
            "dimension INTEGER NOT NULL, metric TEXT NOT NULL, trained INTEGER NOT NULL)"
        )
        connection.execute(
            f"CREATE TABLE {collection}_meta(number INTEGER PRIMARY KEY, "
            "id TEXT NOT NULL UNIQUE, metadata TEXT NOT NULL)"
        )
        connection.execute(f"CREATE VIRTUAL TABLE {collection}_vec USING vec1(vector)")
        model = json.dumps({"index": "flat", "distance": METRICS[metric]})
        connection.execute(
            f"INSERT INTO {collection}_vec(cmd, arg) VALUES ('rebuild', ?)", (model,)
        )
        connection.execute(
            "INSERT INTO skein_collections VALUES (?, ?, ?, 0)", (collection, dimension, metric)
        )
        return Collection(dimension, metric, False)

    def _train(self, connection: sqlite3.Connection, collection: str) -> None:
        """Make the approximate index, once the collection has enough vectors to learn from.
        Vectors that come later go into the same index."""
        config = self.config
        enough = max(MIN_TRAINING, 100 * config.nbucket)  # vec1's docs: 100 for each bucket
        if self._count(connection, collection) < enough:
            return
        wanted: dict[str, Any] = {
            "distance": METRICS[config.metric],
            "nbucket": config.nbucket,
            "quantizer": config.quantizer,
        }
        if config.codesize:
            wanted["codesize"] = config.codesize
        [model] = connection.execute(
            f"SELECT vec1_train(vector, ?) FROM (SELECT vector FROM {collection}_vec "
            "ORDER BY random() LIMIT ?)",
            (json.dumps(wanted), enough),
        ).fetchone()
        connection.execute(
            f"INSERT INTO {collection}_vec(cmd, arg) VALUES ('rebuild', ?)", (model,)
        )
        connection.execute("UPDATE skein_collections SET trained = 1 WHERE name = ?", (collection,))
        self._debug("train", collection, vectors=enough)

    # ---- the file -------------------------------------------------------------------------

    def _resolve(self, path: str) -> Path:
        found = Path(path)
        if found.is_absolute():
            return found
        return (self.project_root if self.project_root is not None else Path.cwd()) / found

    @contextlib.contextmanager
    def _open(self, db: str, write: bool, make: bool = True) -> Iterator[sqlite3.Connection]:
        """The file with vec1 loaded. A writer has one transaction: all of it, or nothing."""
        target = self._resolve(db)
        if not (write and make) and not target.is_file():
            raise refuse(f"{db}: no such file")
        try:
            if write:
                target.parent.mkdir(parents=True, exist_ok=True)
            address = f"{target.absolute().as_uri()}?mode={'rwc' if write else 'ro'}"
            connection = sqlite3.connect(address, uri=True, timeout=WAIT_S, isolation_level=None)
        except (sqlite3.Error, OSError) as error:
            raise DriverError(_one_line(f"{db}: {error}"), kind="unavailable") from None
        try:
            load_extension(connection, self.config.extension_path)
            if write:
                connection.execute("BEGIN IMMEDIATE")
            yield connection
            if write:
                connection.execute("COMMIT")
        except sqlite3.Error as error:
            later = _code(error) in (*BUSY, sqlite3.SQLITE_IOERR, sqlite3.SQLITE_FULL)
            kind = "unavailable" if later else "invalid_request"
            raise DriverError(_one_line(f"{db}: {error}"), kind=kind) from None
        except (OverflowError, UnicodeError) as error:  # a value SQLite cannot take
            raise refuse(_one_line(f"{db}: {error}")) from None
        finally:
            connection.close()  # without a COMMIT nothing of the transaction stays

    def _debug(self, op: str, collection: str, **fields: object) -> None:
        if self.log is not None:
            self.log.debug("vectors", op=op, collection=collection, **fields)


def _code(error: sqlite3.Error) -> int:
    """SQLite's primary result code."""
    return int(getattr(error, "sqlite_errorcode", 0)) & 0xFF


def _one_line(text: str) -> str:
    """The text on one line, without control characters: SQLite repeats names of the file."""
    return " ".join(CONTROLS.sub(" ", text).split())


def library() -> Path | None:
    """The library that was compiled when this package was installed."""
    return next((p for p in sorted(Path(__file__).parent.glob("vec1.*"))), None)


def load_extension(connection: sqlite3.Connection, extension_path: str) -> None:
    """Load vec1, or say what is missing and both ways to get it."""
    path = Path(extension_path) if extension_path else library()
    if not hasattr(connection, "enable_load_extension"):
        problem = "the sqlite3 module of this Python cannot load extensions"
    elif path is None:
        problem = "vec1 was not compiled when this package was installed"
    else:
        try:
            connection.enable_load_extension(True)
            connection.execute("SELECT load_extension(?)", (str(path),))
            connection.enable_load_extension(False)
            return
        except sqlite3.Error as error:
            if _code(error) in BUSY:  # loading reads the file, which another job may hold
                raise
            problem = _one_line(f"cannot load {path}: {error}")
    raise refuse(
        f"{problem}. Two things are needed: a Python whose sqlite3 allows extensions (from uv or "
        "Homebrew, not from python.org), and the vec1 library, compiled at install by a C "
        "compiler or built elsewhere and named in the setting extension_path"
    )


def _blob(vector: list[float]) -> bytes:
    """vec1's format: 32-bit floats in the byte order of the machine."""
    return array.array("f", vector).tobytes()


def _conditions(where: dict[str, Any]) -> tuple[str, list[Any]]:
    """SQL that is true when the metadata has these values. true and false are not 1 and 0."""
    parts, values = ["1"], []
    for key, value in where.items():
        kind = (
            f"type = '{str(value).lower()}'"
            if isinstance(value, bool)
            else ("value IS ? AND type NOT IN ('true', 'false')")
        )
        parts.append(f"EXISTS (SELECT 1 FROM json_each(m.metadata) WHERE key = ? AND {kind})")
        values.append(key)
        if not isinstance(value, bool):
            values.append(value)
    return " AND ".join(parts), values
