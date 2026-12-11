from pathlib import Path

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake

from skein_drivers_files import Files, LocalFiles

FIXTURE = Path(__file__).parent.parent / "fixtures" / "files.yaml"


# contract_suite returns a test class; pytest collects it by its name.
TestFakeFiles = contract_suite(Files, lambda: fake(Files, from_yaml=FIXTURE))


def test_echo_uses_the_prefix(local_files: LocalFiles) -> None:
    assert local_files.echo("hi") == "> hi"


def test_empty_text_is_not_retryable(local_files: LocalFiles) -> None:
    with pytest.raises(DriverError) as error:
        local_files.echo("")
    assert error.value.retryable is False
