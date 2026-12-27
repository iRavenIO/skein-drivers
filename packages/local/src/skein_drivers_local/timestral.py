"""Timestral, Mistral's models for time series (docs/local.md · Timestral). Its package runs them;
this module turns the words of the `forecast` contract into those of the package."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from importlib import import_module
from pathlib import Path
from typing import Any

FILES = ["config.json", "model.safetensors"]
COMMIT = "a534bdbd244d64f3d9d743f46c7bf6fc330ed4ff"  # version 1.0.0; the package is not on PyPI
INSTALL = f'uv add "timestral @ git+https://github.com/mistralai/timestral@{COMMIT}"'
LARGEST = 3.4e38  # the model counts with 32 bits, and takes a larger number for a missing one


class Timestral:
    def __init__(self, folder: Path, device: str) -> None:
        self.model: Any = package().TimestralForecaster.from_pretrained(folder, device=device)
        self.levels: tuple[float, ...] = self.model.quantile_levels

    def forecast(
        self,
        series: Sequence[float] | Mapping[str, Sequence[float]],
        horizon: int,
        covariates: Mapping[str, Sequence[float]],
        quantiles: Sequence[float],
    ) -> list[list[float]]:
        """`horizon` values for each quantile. Raises `ValueError` for what the model cannot
        do."""
        for one in quantiles:
            if not self.levels[0] <= one <= self.levels[-1]:
                raise ValueError(
                    f"the quantile {one:g}: this model gives {self.levels[0]:g} to "
                    f"{self.levels[-1]:g}"
                )
        rows = list(series.values()) if isinstance(series, Mapping) else [series]
        context = [_small(row) for row in rows]
        given = [_small(row) for row in covariates.values()]
        past = [row for row in given if len(row) == len(context[0])]
        known = [row for row in given if len(row) != len(context[0])]
        found = self.model.forecast(
            [context],
            horizon,
            past_covariates=[past] if past else None,
            known_covariates=[known] if known else None,
        )
        steps = found.quantiles[0, 0].tolist()  # the first series; for each step all quantiles
        return [[between(self.levels, step, one) for step in steps] for one in quantiles]


def package() -> Any:
    """The package `timestral`. Raises `ImportError` when it, or what it needs, is missing."""
    return import_module("timestral")


def between(levels: Sequence[float], values: Sequence[float], wanted: float) -> float:
    """The value at a quantile, on the straight line between the two next to it."""
    above = next(i for i, level in enumerate(levels) if level >= wanted)
    if levels[above] == wanted:
        return values[above]
    share = (wanted - levels[above - 1]) / (levels[above] - levels[above - 1])
    return values[above - 1] + share * (values[above] - values[above - 1])


def _small(row: Sequence[float]) -> list[float]:
    numbers = [float(value) for value in row]
    for value in numbers:
        if not abs(value) <= LARGEST:
            raise ValueError(f"{value:g} is too large for this model")
    return numbers
