"""The real package `timestral`, when it is installed, with a tiny model that is made here with
random weights. Nothing is downloaded: the numbers mean nothing, but the shapes, the covariates and
the quantiles are those of the real code (docs/local.md · Timestral)."""

from __future__ import annotations

import importlib
import json
import math
import sys
from pathlib import Path
from typing import Any

import pytest

from skein_drivers_local.timestral import Timestral

LEVELS = (0.1, 0.5, 0.9)
SALES = [float(10 + value % 7) for value in range(100)]


@pytest.fixture(scope="module")
def tiny(tmp_path_factory: pytest.TempPathFactory) -> Path:
    sys.modules.pop("timestral", None)  # the stand-in of another test file
    try:
        timestral: Any = importlib.import_module("timestral")
        torch: Any = importlib.import_module("torch")
        save_file = importlib.import_module("safetensors.torch").save_file
    except ImportError as error:
        pytest.skip(f"{error}: skein-drivers-local[transformers] and timestral are not installed")
    folder = tmp_path_factory.mktemp("models") / "timestral-tiny"
    folder.mkdir()
    config = timestral.TimestralConfig(
        patch_size=8,
        d_model=16,
        num_heads=2,
        mlp_hidden_dim=16,
        block_schedule=("time", "time_variate", "time", "time_variate"),
        quantile_knots=LEVELS,
        block_size=2,
        context_length=256,
    )
    torch.manual_seed(1)
    model = timestral.TimestralModel(config)
    save_file(model.state_dict(), folder / "model.safetensors")
    (folder / "config.json").write_text(json.dumps(config.to_dict()))
    return folder


def forecast(tiny: Path, series: Any = SALES, **more: Any) -> list[list[float]]:
    given = {"horizon": 20, "covariates": {}, "quantiles": [0.1, 0.5, 0.75], **more}
    return Timestral(tiny, "cpu").forecast(series, **given)


def test_a_forecast_of_the_real_code(tiny: Path) -> None:
    low, middle, high = forecast(tiny)
    assert len(low) == len(middle) == len(high) == 20
    assert all(a <= b <= c for a, b, c in zip(low, middle, high, strict=True))
    assert all(math.isfinite(value) for value in [*low, *middle, *high])


def test_series_and_covariates_reach_the_real_code(tiny: Path) -> None:
    alone = forecast(tiny)
    visits = [float(value) for value in range(100)]
    several = forecast(tiny, {"sales": SALES, "visits": visits})
    past = forecast(tiny, covariates={"price": visits})
    known = forecast(tiny, covariates={"holiday": [float(v % 2) for v in range(120)]})
    both = forecast(tiny, covariates={"price": visits, "holiday": [1.0] * 120})
    assert all(len(row) == 20 for found in (several, past, known, both) for row in found)
    assert alone not in (several, past, known, both)


def test_the_levels_of_the_real_code(tiny: Path) -> None:
    assert Timestral(tiny, "cpu").levels == LEVELS
    with pytest.raises(ValueError, match=r"this model gives 0\.1 to 0\.9"):
        forecast(tiny, quantiles=[0.95])
