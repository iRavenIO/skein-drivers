from typing import Any

from skein import Result, when


@when(
    "the next {days:int} days of {sales:json} are forecast",
    drivers={"forecast": ["forecast"]},
    outputs={"middle": "required|list", "model": "required"},
)
def forecast_sales(ctx: Any, days: int, sales: list[float]) -> Result:
    """The median of the coming days."""
    result = ctx.drivers.forecast.forecast(sales, days)
    return Result(0, outputs={"middle": result.quantiles[0.5], "model": result.model})
