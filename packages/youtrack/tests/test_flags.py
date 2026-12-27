"""Every capability with its flag. A wrong flag makes the core repeat a call that must not be
repeated: read a change of this table with care."""

from skein_drivers_openapi import flags
from skein_drivers_youtrack import YouTrack

FLAGS = {
    "get_issues": "read_only",
    "get_issues_by_id": "read_only",
    "get_issues_comments": "read_only",
    "post_issues": "",
    "post_issues_comments": "",
    "post_commands": "",
    "get_articles": "read_only",
    "api_get": "read_only",
    "api_head": "read_only",
    "api_download": "idempotent",
    "api_post": "",
    "api_delete": "idempotent",
}


def test_the_flag_of_every_capability() -> None:
    assert flags(YouTrack) == FLAGS
    assert set(YouTrack.operations) <= set(FLAGS)
