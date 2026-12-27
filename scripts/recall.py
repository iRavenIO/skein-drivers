"""How many of the real nearest neighbours `SqliteVectors` finds (docs/vectors.md · Recall).

    make recall

It makes 2,000 random vectors, asks 100 questions, and compares each answer with an exact
search in plain Python. recall@10 is the share of the ten real neighbours that were found.
"""

from __future__ import annotations

import math
import random
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_vectors import SqliteVectors

COUNT, QUESTIONS, DIMENSION, K = 2000, 100, 64, 10
SETTINGS: list[dict[str, Any]] = [
    {"index": "flat"},
    {"index": "ann", "nbucket": 16, "nprobe": 0.25},
    {"index": "ann", "nbucket": 16, "nprobe": 0.5, "overfetch": 10},
]


def unit(numbers: random.Random, center: list[float]) -> list[float]:
    """A vector of length 1 near `center`: real embeddings come in groups too."""
    vector = [c + numbers.gauss(0, 0.6) for c in center]
    length = math.hypot(*vector)
    return [v / length for v in vector]


def main() -> int:
    numbers = random.Random(1)
    centers = [[numbers.gauss(0, 1) for _ in range(DIMENSION)] for _ in range(20)]
    made = [unit(numbers, numbers.choice(centers)) for _ in range(COUNT + QUESTIONS)]
    vectors, questions = made[:COUNT], made[COUNT:]
    exact = []
    for question in questions:
        near = (
            [(-math.sumprod(question, v), n) for n, v in enumerate(vectors)]
            if hasattr(math, "sumprod")
            else [
                (-sum(a * b for a, b in zip(question, v, strict=True)), n)
                for n, v in enumerate(vectors)
            ]
        )
        exact.append({str(n) for _, n in sorted(near)[:K]})
    with tempfile.TemporaryDirectory() as folder:
        for number, settings in enumerate(SETTINGS):
            driver = driver_for_test(SqliteVectors, root=Path(folder), settings=settings)
            db = f"{number}.db"
            started = time.monotonic()
            try:
                driver.upsert(db, "recall", [str(n) for n in range(COUNT)], vectors)
            except DriverError as error:
                print(error.message, file=sys.stderr)
                return 1
            build = time.monotonic() - started
            started = time.monotonic()
            found = [{hit.id for hit in driver.query(db, "recall", q, K)} for q in questions]
            each = (time.monotonic() - started) / QUESTIONS
            recall = sum(len(f & e) for f, e in zip(found, exact, strict=True)) / (K * QUESTIONS)
            print(
                f"recall@{K} {recall:.3f}  build {build:.2f} s  query {each * 1000:.1f} ms  "
                f"{settings}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
