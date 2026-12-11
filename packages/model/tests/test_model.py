from pathlib import Path

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake

from skein_drivers_model import LocalModel, Model

FIXTURE = Path(__file__).parent.parent / "fixtures" / "model.yaml"


# contract_suite returns a test class; pytest collects it by its name.
TestFakeModel = contract_suite(Model, lambda: fake(Model, from_yaml=FIXTURE))


def test_echo_uses_the_prefix(local_model: LocalModel) -> None:
    assert local_model.echo("hi") == "> hi"


def test_empty_text_is_not_retryable(local_model: LocalModel) -> None:
    with pytest.raises(DriverError) as error:
        local_model.echo("")
    assert error.value.retryable is False
