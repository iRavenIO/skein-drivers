from pathlib import Path

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake

from skein_drivers_example import Example, LocalExample

FIXTURE = Path(__file__).parent.parent / "fixtures" / "example.yaml"


# contract_suite returns a test class; pytest collects it by its name.
TestFakeExample = contract_suite(Example, lambda: fake(Example, from_yaml=FIXTURE))


def test_echo_uses_the_prefix(local_example: LocalExample) -> None:
    assert local_example.echo("hi") == "> hi"


def test_empty_text_is_not_retryable(local_example: LocalExample) -> None:
    with pytest.raises(DriverError) as error:
        local_example.echo("")
    assert error.value.retryable is False
