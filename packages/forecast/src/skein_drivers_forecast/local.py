"""`LocalForecast`: the `Forecast` contract over the API of a local model (docs/forecast.md · The
API of a local model). The model server of `skein-drivers-local` offers that API."""

from __future__ import annotations

import http.client
import json
import math
import re
import time
from collections.abc import Mapping, Sequence
from urllib.parse import SplitResult, urlsplit

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_forecast.contract import Forecast, ForecastResult, Values

PATH = "/v1/forecast"
CONNECT_S = 10.0
MAX_MESSAGE = 300
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")
_KINDS = {401: "auth", 403: "auth", 404: "not_found", 408: "timeout", 429: "rate_limit"}


class LocalForecast(Forecast):
    """Asks a model server, such as the one of `skein-drivers-local`."""

    class Config(Settings):
        base_url: str = setting(doc="Where the server is, for example http://127.0.0.1:18080.")
        timeout_s: float = setting(300.0, doc="Seconds before a request gives up.")

        def __post_init__(self) -> None:
            _address(self.base_url)

    config: Config  # the core sets it before a capability runs

    def forecast(
        self,
        series: Values | Mapping[str, Values],
        horizon: int,
        *,
        covariates: Mapping[str, Values] | None = None,
        quantiles: Sequence[float] = (0.1, 0.5, 0.9),
    ) -> ForecastResult:
        asked = {
            "series": _named(series) if isinstance(series, Mapping) else list(series),
            "horizon": horizon,
            "covariates": _named(covariates or {}),
            "quantiles": list(quantiles),
        }
        started = time.monotonic()
        result = _result(self._post(json.dumps(asked).encode()), horizon, quantiles)
        if self.log is not None:
            self.log.info(
                "forecast call",
                model=_one_line(result.model),
                horizon=horizon,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        return result

    def _post(self, body: bytes) -> bytes:
        """The answer to a request. No proxy is asked: the server is near."""
        url = _address(self.config.base_url)
        kind = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
        connection = kind(url.hostname or "", url.port, timeout=CONNECT_S)
        try:
            try:
                connection.connect()
            except OSError as error:
                raise DriverError(
                    _one_line(f"nothing answers at {_shown(self.config.base_url)}: {error}"),
                    kind="unavailable",
                    data={"sent": False},
                ) from None
            connection.sock.settimeout(self.config.timeout_s)
            path = url.path.rstrip("/") + PATH
            connection.request("POST", path, body, {"Content-Type": "application/json"})
            answer = connection.getresponse()
            data = answer.read()
        except TimeoutError:
            raise DriverError(
                f"{_shown(self.config.base_url)} gave no answer in {self.config.timeout_s:g} s",
                kind="timeout",
            ) from None
        except (OSError, http.client.HTTPException) as error:
            raise DriverError(
                _one_line(
                    f"{_shown(self.config.base_url)} broke off: {type(error).__name__} {error}"
                ),
                kind="unavailable",
            ) from None
        finally:
            connection.close()
        if answer.status != 200:
            raise self._refused(answer.status, data)
        return data

    def _refused(self, status: int, data: bytes) -> DriverError:
        try:
            said = _one_line(str(json.loads(data)["error"]))[:MAX_MESSAGE]
        except (ValueError, KeyError, TypeError):
            said = "no reason given"
        kind = "unavailable" if status >= 500 else _KINDS.get(status, "invalid_request")
        return DriverError(
            f"{_shown(self.config.base_url)} answered with status {status}: {said}",
            kind=kind,
            data={"status": status},
        )


def _one_line(text: str) -> str:
    """The text on one line, without control characters."""
    return " ".join(CONTROLS.sub(" ", text).split())


def _address(url: str) -> SplitResult:
    try:
        found = urlsplit(url)
        good = found.scheme in ("http", "https") and bool(found.hostname)
        _ = found.port  # it is read only now, and may be no number
    except ValueError:
        good = False
    if not good:
        raise ValueError(
            f"base_url is {_shown(url)!r}; give an address like http://127.0.0.1:18080"
        )
    return found


def _named(series: Mapping[str, Values]) -> dict[str, list[float]]:
    return {name: list(values) for name, values in series.items()}


def _result(data: bytes, horizon: int, quantiles: Sequence[float]) -> ForecastResult:
    """The answer, checked: a list of `horizon` numbers for each quantile that was asked."""
    try:
        answer = json.loads(data)
        rows = [[float(value) for value in row] for row in answer["values"]]
        if answer["quantiles"] != list(quantiles) or len(rows) != len(quantiles):
            raise ValueError("other quantiles than those asked for")
        if any(len(row) != horizon or not all(map(math.isfinite, row)) for row in rows):
            raise ValueError(f"not {horizon} finite numbers for each quantile")
        model = str(answer["model"])
    except (ValueError, KeyError, TypeError) as error:
        raise DriverError(
            _one_line(f"the answer of the server is no forecast: {type(error).__name__} {error}"),
            kind="invalid_request",
        ) from None
    return ForecastResult(dict(zip(quantiles, rows, strict=True)), horizon, model)


def _shown(url: str) -> str:
    """`url` without its name, password, query and fragment: any of them may be secret. All up
    to the last @ goes, since a password may hold a / or a ?."""
    scheme, slashes, rest = url.partition("//") if "//" in url else ("", "", url)
    return scheme + slashes + re.split(r"[?#]", rest.rpartition("@")[2], maxsplit=1)[0]
