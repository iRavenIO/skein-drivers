from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake

from skein_drivers_vectors import Vectors

FIXTURE = Path(__file__).parent.parent / "fixtures" / "vectors.yaml"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeVectors = contract_suite(Vectors, lambda: fake(Vectors, from_yaml=FIXTURE), samples=FIXTURE)

UPSERT: dict[str, Any] = {"ids": ["a", "b"], "vectors": [[1, 0], [0, 1]]}


@pytest.mark.parametrize(
    ("capability", "params", "message"),
    [
        ("count", {"collection": "a-b"}, "collection 'a-b': a name is a letter"),
        ("count", {"collection": 'x"; DROP TABLE y'}, "a name is a letter"),
        ("upsert", {**UPSERT, "ids": ["a"]}, "1 ids and 2 vectors"),
        ("upsert", {**UPSERT, "ids": ["a", "a"]}, "id 'a' appears twice"),
        ("upsert", {**UPSERT, "ids": ["a", ""]}, "an id is a text that is not empty"),
        ("upsert", {**UPSERT, "vectors": [[1, 0], [1]]}, "'b' has 1 numbers, the first has 2"),
        ("upsert", {**UPSERT, "vectors": [[1, 0], []]}, "'b' is not a list of numbers"),
        ("upsert", {**UPSERT, "vectors": [[1, 0], [1, math.nan]]}, "not a finite number"),
        ("upsert", {**UPSERT, "metadata": [{}]}, "2 ids and 1 metadata"),
        ("upsert", {**UPSERT, "metadata": [{}, "x"]}, "metadata of 'b' is not an object"),
        ("upsert", {**UPSERT, "metadata": [{}, {"x": {1}}]}, "metadata of 'b' is not JSON"),
        ("query", {"vector": [1.0], "k": 0}, "k is a whole number of 1 or more, not 0"),
        ("query", {"vector": ["1"]}, "the vector has '1'"),
        ("query", {"vector": [1.0], "where": {"tag": ["x"]}}, "where tag: compare with a text"),
        ("delete", {"ids": [7]}, "an id is a text"),
    ],
)
def test_what_the_contract_refuses(capability: str, params: dict[str, Any], message: str) -> None:
    driver = fake(Vectors, from_yaml=FIXTURE)
    with pytest.raises(DriverError) as error:
        getattr(driver, capability)(**{"db": "x.db", "collection": "notes", **params})
    assert message in error.value.message
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
