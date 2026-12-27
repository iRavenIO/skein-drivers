from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake, run_flow

from skein_drivers_forecast import Forecast

HERE = Path(__file__).parent
FIXTURE = HERE.parent / "fixtures" / "forecast.yaml"
PROJECT = HERE / "project"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeForecast = contract_suite(
    Forecast, lambda: fake(Forecast, from_yaml=FIXTURE), samples=FIXTURE
)


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"horizon": 0}, "horizon is a whole number of 1 or more, not 0"),
        ({"horizon": 1.5}, "horizon is a whole number"),
        ({"horizon": True}, "horizon is a whole number"),
        ({"series": []}, "series is empty"),
        ({"series": "123"}, "series is a list of numbers"),
        ({"series": [1.0, math.nan]}, "series: value 1 is nan, not a finite number"),
        ({"series": [1.0, "2"]}, "series: value 1 is '2'"),
        ({"series": [True]}, "series: value 0 is True"),
        ({"series": {}}, "series: it is empty"),
        ({"series": {"a": [1.0], "b": [1.0, 2.0]}}, "series: not all of one length"),
        ({"series": {"a": [math.inf]}}, "series a: value 0 is inf"),
        ({"covariates": [1.0]}, "covariates is an object"),
        ({"covariates": {"holiday": [0.0]}}, "covariate holiday has 1 values; it needs 3"),
        ({"quantiles": ()}, "quantiles are numbers between 0 and 1"),
        ({"quantiles": (0.0, 0.5)}, "quantiles are numbers between 0 and 1"),
        ({"quantiles": (0.9, 0.1)}, "quantiles go from low to high"),
        ({"quantiles": (0.5, 0.5)}, "quantiles go from low to high"),
    ],
)
def test_what_the_contract_refuses(change: dict[str, Any], message: str) -> None:
    driver: Any = fake(Forecast, from_yaml=FIXTURE)
    with pytest.raises(DriverError) as error:
        driver.forecast(**{"series": [1.0, 2.0, 3.0], "horizon": 2, **change})
    assert message in error.value.message
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)


@pytest.mark.parametrize(
    "more",
    [
        {"series": {"sales": [1, 2, 3], "visits": [4, 5, 6]}},
        {"covariates": {"price": [1.0, 1.0, 2.0]}},
        {"covariates": {"holiday": [0, 0, 1, 0, 1]}},
        {"quantiles": (0.05, 0.95)},
    ],
)
def test_what_the_contract_takes(more: dict[str, Any]) -> None:
    driver: Any = fake(Forecast, from_yaml=FIXTURE)
    result = driver.forecast(**{"series": [1.0, 2.0, 3.0], "horizon": 2, **more})
    assert all(len(values) == result.horizon for values in result.quantiles.values())


def test_a_feature_runs_on_the_fake() -> None:
    result = run_flow(
        PROJECT / "flows" / "sales.skein",
        {"sales": [1.0, 2.0, 3.0]},
        drivers={"forecast": fake(Forecast, from_yaml=FIXTURE)},
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("next") == {"middle": [4.0, 5.0], "model": "fake"}


def test_a_project_can_bring_its_own_implementation() -> None:
    result = run_flow(PROJECT / "flows" / "sales.skein", {"sales": [1.0, 2.0, 3.0]}, root=PROJECT)
    assert result.status == "passed", result.explain()
    assert result.outputs("next") == {"middle": [3.0, 3.0], "model": "repeat-last"}


@pytest.mark.parametrize("change", [{"series": [10**400]}, {"quantiles": None}])
def test_a_wrong_argument_is_no_raw_exception(change: dict[str, Any]) -> None:
    given = {"series": [1.0], "horizon": 1, "covariates": None, "quantiles": (0.5,)}
    with pytest.raises(DriverError) as error:
        fake(Forecast, from_yaml=FIXTURE).precheck("forecast", {**given, **change})
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
