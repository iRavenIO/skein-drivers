"""A stand-in for Mistral's package `timestral` 1.0.0, with the names and the shapes of its
`forecaster.py` and without PyTorch. The model is a folder with `config.json`: the forecast of a
step is the last value of the first series, plus `drift` for each step, plus the quantile, plus the
last value of each covariate and of each other series."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

__version__ = "1.0.0"


class _Tensor:
    """Just enough of a tensor: `quantiles[0, 0].tolist()`."""

    def __init__(self, values: Any) -> None:
        self.values = values

    def __getitem__(self, index: tuple[int, ...]) -> _Tensor:
        found = self.values
        for one in index:
            found = found[one]
        return _Tensor(found)

    def tolist(self) -> Any:
        return self.values


class Forecast:
    def __init__(self, quantiles: _Tensor, quantile_levels: tuple[float, ...]) -> None:
        self.quantiles, self.quantile_levels = quantiles, quantile_levels


class TimestralForecaster:
    def __init__(self, config: dict[str, Any], device: str) -> None:
        self.config, self.device = config, device
        self.quantile_levels = tuple(config["quantile_knots"])

    @classmethod
    def from_pretrained(cls, path_or_repo_id: str | Path, device: str = "cpu") -> Any:
        if device not in ("cpu", "cuda"):
            raise RuntimeError(f"Expected one of cpu, cuda device type: {device}")
        text = (Path(path_or_repo_id) / "config.json").read_text()
        return cls(json.loads(text), device)

    def forecast(
        self,
        context: Any,
        prediction_length: int,
        past_covariates: Any = None,
        known_covariates: Any = None,
    ) -> Forecast:
        (series,) = context
        length = len(series[0])
        past = past_covariates[0] if past_covariates is not None else []
        known = known_covariates[0] if known_covariates is not None else []
        assert all(len(row) == length for row in [*series, *past])
        assert all(len(row) == length + prediction_length for row in known)
        start = series[0][-1] + sum(row[-1] for row in [*series[1:], *past, *known])
        rows = [
            [start + self.config["drift"] * step + level for level in self.quantile_levels]
            for step in range(1, prediction_length + 1)
        ]
        return Forecast(_Tensor([[rows]]), self.quantile_levels)
