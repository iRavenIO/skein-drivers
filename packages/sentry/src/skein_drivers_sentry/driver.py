"""The driver and its fake. The contract is in `generated.py`."""

from collections.abc import Mapping
from typing import Any, ClassVar

from skein import setting

from skein_drivers_openapi import LinkPaging, OpenApiConfig, OpenApiDriver, Paging, ScriptedOpenApi
from skein_drivers_sentry.generated import Sentry

# The operations that give a file as it is: always, or when `download` is asked for.
FILES = {"get_organization_preprod_artifact_snapshot_image"}


class SentryApi(Sentry, OpenApiDriver):
    """Calls Sentry."""

    class Config(OpenApiConfig):
        base_url: str = setting(Sentry.server, doc="The address of the service.")

    config: Config
    # The `Link` header names the next page; on the last one it says `results="false"`.
    paging: ClassVar[Paging | None] = LinkPaging(param="cursor", max_size=100)
    login_paths = ("/auth/login/",)
    fresh_secrets = {
        "create_organization_auth_token": ("token",),
        **dict.fromkeys(
            (
                "list_organization_project_keys",
                "list_project_keys",
                "create_project_key",
                "get_project_key",
                "update_project_key",
                "list_a_project_s_service_hooks",
                "register_a_new_service_hook",
                "retrieve_a_service_hook",
                "update_a_service_hook",
            ),
            ("secret",),
        ),
        **dict.fromkeys(
            ("list_organization_sentry_apps", "get_sentry_app", "update_sentry_app"),
            ("clientSecret",),
        ),
        "get_project": ("securityToken",),
        "update_project": ("securityToken",),
    }

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        return name in FILES or bool(given.get("download"))


class ScriptedSentry(Sentry, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
