"""The driver and its fake. The contract is in `generated.py`."""

from collections.abc import Mapping
from typing import Any, ClassVar

from skein import setting

from skein_drivers_gitea.generated import Gitea
from skein_drivers_openapi import (
    OpenApiConfig,
    OpenApiDriver,
    PagePaging,
    Paging,
    ScriptedOpenApi,
)

# The operations that give the content of a file, which may well be JSON.
FILES = {
    "repo_compare_diff",
    "repo_download_commit_diff_or_patch",
    "repo_download_pull_diff_or_patch",
    "repo_get_raw_file",
    "repo_get_raw_file_or_lfs",
}


class GiteaApi(Gitea, OpenApiDriver):
    """Calls a Gitea or a Forgejo server."""

    class Config(OpenApiConfig):
        base_url: str = setting(
            doc="The address of the API of the server, such as https://git.example.com/api/v1."
        )

    config: Config
    # A server gives at most MAX_RESPONSE_ITEMS entries, 50 unless its owner changed that.
    paging: ClassVar[Paging | None] = PagePaging(size_param="limit", max_size=50)
    login_paths = ("/user/login",)
    fresh_secrets = {
        "admin_create_runner_registration_token": ("token",),
        "org_create_runner_registration_token": ("token",),
        "repo_create_runner_registration_token": ("token",),
        "user_create_runner_registration_token": ("token",),
        "repo_create_deploy_token": ("token",),
        "user_create_token": ("sha1",),
        "user_create_o_auth2_application": ("client_secret",),
        "user_update_o_auth2_application": ("client_secret",),
        **{
            f"{owner}_{verb}": ("authorization_header",)
            for owner in ("admin", "org", "repo", "user")
            for verb in ("list_hooks", "create_hook", "get_hook", "edit_hook")
        },
    }

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        """Only a list that has the parameter `page` has pages."""
        params = self.operations[name].get("params", {})
        return self.paging if "query page" in params.values() else None

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        return name in FILES


class ScriptedGitea(Gitea, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
