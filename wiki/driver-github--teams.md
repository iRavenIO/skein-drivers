# Driver `github`: teams

[All groups](driver-github.md)

## Capabilities

### `teams_list(org: str, per_page: int | None = None, page: int | None = None, team_type: str | None = None) -> Any`

List teams.

`GET /orgs/{org}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_create(org: str, body: dict[str, typing.Any]) -> Any`

Create a team.

`POST /orgs/{org}/teams`

- Flags: neither
- A step that uses it is safe: no

### `teams_get_by_name(org: str, team_slug: str) -> Any`

Get a team by name.

`GET /orgs/{org}/teams/{team_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_update_in_org(org: str, team_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a team.

`PATCH /orgs/{org}/teams/{team_slug}`

- Flags: neither
- A step that uses it is safe: no

### `teams_delete_in_org(org: str, team_slug: str) -> Any`

Delete a team.

`DELETE /orgs/{org}/teams/{team_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_list_pending_invitations_in_org(org: str, team_slug: str, per_page: int | None = None, page: int | None = None) -> Any`

List pending team invitations.

`GET /orgs/{org}/teams/{team_slug}/invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_list_members_in_org(org: str, team_slug: str, role: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List team members.

`GET /orgs/{org}/teams/{team_slug}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_get_membership_for_user_in_org(org: str, team_slug: str, username: str) -> Any`

Get team membership for a user.

`GET /orgs/{org}/teams/{team_slug}/memberships/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_add_or_update_membership_for_user_in_org(org: str, team_slug: str, username: str, body: dict[str, typing.Any] | None = None) -> Any`

Add or update team membership for a user.

`PUT /orgs/{org}/teams/{team_slug}/memberships/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_remove_membership_for_user_in_org(org: str, team_slug: str, username: str) -> Any`

Remove team membership for a user.

`DELETE /orgs/{org}/teams/{team_slug}/memberships/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_list_repos_in_org(org: str, team_slug: str, per_page: int | None = None, page: int | None = None) -> Any`

List team repositories.

`GET /orgs/{org}/teams/{team_slug}/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_check_permissions_for_repo_in_org(org: str, team_slug: str, owner: str, repo: str) -> Any`

Check team permissions for a repository.

`GET /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_add_or_update_repo_permissions_in_org(org: str, team_slug: str, owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Add or update team repository permissions.

`PUT /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_remove_repo_in_org(org: str, team_slug: str, owner: str, repo: str) -> Any`

Remove a repository from a team.

`DELETE /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_list_child_in_org(org: str, team_slug: str, per_page: int | None = None, page: int | None = None) -> Any`

List child teams.

`GET /orgs/{org}/teams/{team_slug}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_get_legacy(team_id: int) -> Any`

Get a team (Legacy). Deprecated.

`GET /teams/{team_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_update_legacy(team_id: int, body: dict[str, typing.Any]) -> Any`

Update a team (Legacy). Deprecated.

`PATCH /teams/{team_id}`

- Flags: neither
- A step that uses it is safe: no

### `teams_delete_legacy(team_id: int) -> Any`

Delete a team (Legacy). Deprecated.

`DELETE /teams/{team_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_list_pending_invitations_legacy(team_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List pending team invitations (Legacy). Deprecated.

`GET /teams/{team_id}/invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_list_members_legacy(team_id: int, role: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List team members (Legacy). Deprecated.

`GET /teams/{team_id}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_get_member_legacy(team_id: int, username: str) -> Any`

Get team member (Legacy). Deprecated.

`GET /teams/{team_id}/members/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_add_member_legacy(team_id: int, username: str) -> Any`

Add team member (Legacy). Deprecated.

`PUT /teams/{team_id}/members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_remove_member_legacy(team_id: int, username: str) -> Any`

Remove team member (Legacy). Deprecated.

`DELETE /teams/{team_id}/members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_get_membership_for_user_legacy(team_id: int, username: str) -> Any`

Get team membership for a user (Legacy). Deprecated.

`GET /teams/{team_id}/memberships/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_add_or_update_membership_for_user_legacy(team_id: int, username: str, body: dict[str, typing.Any] | None = None) -> Any`

Add or update team membership for a user (Legacy). Deprecated.

`PUT /teams/{team_id}/memberships/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_remove_membership_for_user_legacy(team_id: int, username: str) -> Any`

Remove team membership for a user (Legacy). Deprecated.

`DELETE /teams/{team_id}/memberships/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_list_repos_legacy(team_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List team repositories (Legacy). Deprecated.

`GET /teams/{team_id}/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_check_permissions_for_repo_legacy(team_id: int, owner: str, repo: str) -> Any`

Check team permissions for a repository (Legacy). Deprecated.

`GET /teams/{team_id}/repos/{owner}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_add_or_update_repo_permissions_legacy(team_id: int, owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Add or update team repository permissions (Legacy). Deprecated.

`PUT /teams/{team_id}/repos/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_remove_repo_legacy(team_id: int, owner: str, repo: str) -> Any`

Remove a repository from a team (Legacy). Deprecated.

`DELETE /teams/{team_id}/repos/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `teams_list_child_legacy(team_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List child teams (Legacy). Deprecated.

`GET /teams/{team_id}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `teams_list_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List teams for the authenticated user.

`GET /user/teams`

- Flags: read-only
- A step that uses it is safe: yes
