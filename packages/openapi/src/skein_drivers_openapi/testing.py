"""For the tests of a generated driver (docs/openapi.md · Testing a driver)."""

from __future__ import annotations

import functools
from typing import Any

from skein.testing import contract_suite

from skein_drivers_openapi.methods import GRAPHQL, RAW, flag_of, flags
from skein_drivers_openapi.scripted import ScriptedOpenApi


def openapi_contract(scripted: type[ScriptedOpenApi]) -> type:
    """A test class for a generated driver: the core's contract suite over its fake, and that
    every flag follows from the HTTP method.

        TestPets = openapi_contract(ScriptedPets)
    """
    contract = scripted.contract_class()
    # One fake for the whole suite: a contract can have a thousand tests, and making a fake
    # reads the whole contract.
    made = functools.cache(lambda: scripted(empty=True))
    has_graphql = "graphql" in flags(contract)
    samples = {name: {"query": "{ viewer }"} for name in GRAPHQL} if has_graphql else {}
    suite: Any = contract_suite(contract, made, samples=samples)

    def test_the_flags_follow_from_the_methods(self: Any) -> None:
        rows = scripted.operations.items()
        expected = {name: flag_of(method) for name, method in RAW.items()}
        expected["api_download"] = "idempotent"
        expected |= {n: "" if row.get("unsafe") else flag_of(row["method"]) for n, row in rows}
        assert flags(contract) == expected | (GRAPHQL if has_graphql else {})

    def test_the_recorded_answers_can_be_read(self: Any) -> None:
        scripted()

    suite.test_the_flags_follow_from_the_methods = test_the_flags_follow_from_the_methods
    suite.test_the_recorded_answers_can_be_read = test_the_recorded_answers_can_be_read
    found: type = suite
    return found
