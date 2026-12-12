"""T8.1: each implementation says which optional features it offers (docs/model.md · Features),
and a call that needs a missing one fails before any request."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model import Model
from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.openai import OpenAIModel

ALL = frozenset({"structured", "images", "temperature"})


def test_the_contract_knows_the_features_of_the_docs() -> None:
    assert Model.features == ALL


@pytest.mark.parametrize(
    ("implementation", "features"),
    [(OpenAIModel, ALL), (AnthropicModel, ALL)],
)
def test_each_implementation_offers_what_the_docs_say(
    implementation: type[Model], features: frozenset[str]
) -> None:
    assert implementation.features == features


class _NoImages(OpenAIModel):
    features: ClassVar[frozenset[str]] = frozenset({"structured", "temperature"})


def test_a_missing_feature_fails_before_any_request(tmp_path: Path) -> None:
    model = driver_for_test(
        _NoImages,
        root=tmp_path,
        settings={"model": "m"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": "k"},
    )
    model._client = lambda: pytest.fail("no request may be sent")  # type: ignore[method-assign]
    with pytest.raises(DriverError, match="openai does not take images") as caught:
        model._require("images", "images")
    assert caught.value.retryable is False
    model._require("structured", "structured answers")
