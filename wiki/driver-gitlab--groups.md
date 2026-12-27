# Driver `gitlab`: Groups

[All groups](driver-gitlab.md)

## Capabilities

### `put_groups_security_settings(id: str | int, body: dict[str, typing.Any]) -> Any`

Update group security settings.

`PUT /api/v4/groups/{id}/security_settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_billable_members(id: str, page: int | None = None, per_page: int | None = None, search: str | None = None, sort: str | None = None) -> Any`

List all billable group members.

`GET /api/v4/groups/{id}/billable_members`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_uploads_authorize(id: str | int) -> Any`

Workhorse authorize the file upload.

`POST /api/v4/groups/{id}/uploads/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_uploads(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload a file to a group.

`POST /api/v4/groups/{id}/uploads`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_uploads(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all uploads for a group.

`GET /api/v4/groups/{id}/uploads`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_uploads_by_upload_id(id: str | int, upload_id: int) -> Any`

Download an uploaded file by ID.

`GET /api/v4/groups/{id}/uploads/{upload_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_uploads_by_upload_id(id: str | int, upload_id: int) -> Any`

Delete an uploaded file by ID.

`DELETE /api/v4/groups/{id}/uploads/{upload_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_uploads_by_filename(id: str | int, secret: str, filename: str) -> Any`

Download an uploaded file by secret and filename.

`GET /api/v4/groups/{id}/uploads/{secret}/{filename}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_uploads_by_filename(id: str | int, secret: str, filename: str) -> Any`

Delete an uploaded file by secret and filename.

`DELETE /api/v4/groups/{id}/uploads/{secret}/{filename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_issues(id: str, with_labels_details: bool | None = None, state: str | None = None, closed_by_id: int | None = None, order_by: str | None = None, sort: str | None = None, due_date: str | None = None, issue_type: str | None = None, labels: list[str] | None = None, milestone: str | None = None, milestone_id: str | None = None, iids: list[int] | None = None, search: str | None = None, in_: str | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_milestone_id: str | None = None, not_iids: list[int] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | None = None, not_assignee_username: list[str] | None = None, not_weight: int | None = None, not_iteration_id: int | str | None = None, not_iteration_title: str | None = None, scope: str | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, weight: int | str | None = None, epic_id: int | str | None = None, health_status: str | None = None, iteration_id: int | str | None = None, iteration_title: str | None = None, page: int | None = None, per_page: int | None = None, non_archived: bool | None = None) -> Any`

List all issues for a group.

`GET /api/v4/groups/{id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_issues_statistics(id: str, labels: list[str] | None = None, milestone: str | None = None, milestone_id: str | None = None, iids: list[int] | None = None, search: str | None = None, in_: str | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_milestone_id: str | None = None, not_iids: list[int] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | None = None, not_assignee_username: list[str] | None = None, not_weight: int | None = None, not_iteration_id: int | str | None = None, not_iteration_title: str | None = None, scope: str | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, weight: int | str | None = None, epic_id: int | str | None = None, health_status: str | None = None, iteration_id: int | str | None = None, iteration_title: str | None = None) -> Any`

Retrieve issues statistics for a group.

`GET /api/v4/groups/{id}/issues_statistics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_placeholder_reassignments(id: str) -> Any`

Retrieve pending reassignments.

`GET /api/v4/groups/{id}/placeholder_reassignments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_placeholder_reassignments(id: str, body: dict[str, typing.Any]) -> Any`

Reassign placeholders.

`POST /api/v4/groups/{id}/placeholder_reassignments`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_placeholder_reassignments_authorize(id: str) -> Any`

Workhorse authorization for the reassignment CSV file.

`POST /api/v4/groups/{id}/placeholder_reassignments/authorize`

- Flags: neither
- A step that uses it is safe: no

### `get_groups(statistics: bool | None = None, archived: bool | None = None, skip_groups: list[int] | None = None, all_available: bool | None = None, visibility: str | None = None, search: str | None = None, owned: bool | None = None, order_by: str | None = None, sort: str | None = None, min_access_level: int | None = None, top_level_only: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, repository_storage: str | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all groups.

`GET /api/v4/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups(body: dict[str, typing.Any]) -> Any`

Create a group.

`POST /api/v4/groups`

- Flags: neither
- A step that uses it is safe: no

### `put_groups_by_id(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update group attributes.

`PUT /api/v4/groups/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_by_id(id: str, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None, with_projects: bool | None = None) -> Any`

Retrieve a group.

`GET /api/v4/groups/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_by_id(id: str) -> Any`

Schedule a group for deletion.

`DELETE /api/v4/groups/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_archive(id: str) -> Any`

Archive a group.

`POST /api/v4/groups/{id}/archive`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_unarchive(id: str) -> Any`

Unarchive a group.

`POST /api/v4/groups/{id}/unarchive`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_restore(id: str) -> Any`

Restore a group.

`POST /api/v4/groups/{id}/restore`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_groups_shared(id: str, skip_groups: list[int] | None = None, visibility: str | None = None, search: str | None = None, min_access_level: int | None = None, order_by: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all shared groups.

`GET /api/v4/groups/{id}/groups/shared`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_invited_groups(id: str, relation: list[str] | None = None, search: str | None = None, min_access_level: int | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all invited groups.

`GET /api/v4/groups/{id}/invited_groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_projects(id: str, active: bool | None = None, archived: bool | None = None, visibility: str | None = None, search: str | None = None, order_by: str | None = None, sort: str | None = None, simple: bool | None = None, owned: bool | None = None, starred: bool | None = None, with_issues_enabled: bool | None = None, with_merge_requests_enabled: bool | None = None, with_shared: bool | None = None, include_subgroups: bool | None = None, include_ancestor_groups: bool | None = None, min_access_level: int | None = None, id_after: int | None = None, id_before: int | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None, with_security_reports: bool | None = None) -> Any`

List all projects in a group.

`GET /api/v4/groups/{id}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_projects_shared(id: str, archived: bool | None = None, visibility: str | None = None, search: str | None = None, order_by: str | None = None, sort: str | None = None, simple: bool | None = None, starred: bool | None = None, with_issues_enabled: bool | None = None, with_merge_requests_enabled: bool | None = None, min_access_level: int | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all shared projects.

`GET /api/v4/groups/{id}/projects/shared`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_subgroups(id: str, statistics: bool | None = None, archived: bool | None = None, skip_groups: list[int] | None = None, all_available: bool | None = None, visibility: str | None = None, search: str | None = None, owned: bool | None = None, order_by: str | None = None, sort: str | None = None, min_access_level: int | None = None, top_level_only: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, repository_storage: str | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all subgroups.

`GET /api/v4/groups/{id}/subgroups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_descendant_groups(id: str, statistics: bool | None = None, archived: bool | None = None, skip_groups: list[int] | None = None, all_available: bool | None = None, visibility: str | None = None, search: str | None = None, owned: bool | None = None, order_by: str | None = None, sort: str | None = None, min_access_level: int | None = None, top_level_only: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, repository_storage: str | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all descendant groups.

`GET /api/v4/groups/{id}/descendant_groups`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_projects_by_project_id(id: str, project_id: str) -> Any`

Transfer a project to a group.

`POST /api/v4/groups/{id}/projects/{project_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_transfer_locations(id: str, search: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all transfer locations for a group.

`GET /api/v4/groups/{id}/transfer_locations`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_transfer(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Transfer a group.

`POST /api/v4/groups/{id}/transfer`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_transfer_to_organization(id: str, body: dict[str, typing.Any]) -> Any`

Transfer a group to an organization.

`POST /api/v4/groups/{id}/transfer_to_organization`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_share(id: str, body: dict[str, typing.Any]) -> Any`

Add a group to a group.

`POST /api/v4/groups/{id}/share`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_share_by_group_id(id: str, group_id: int) -> Any`

Remove a group from a group.

`DELETE /api/v4/groups/{id}/share/{group_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_shared_projects_by_project_id(id: str, project_id: int) -> Any`

Remove a shared project from a group.

`DELETE /api/v4/groups/{id}/shared_projects/{project_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_audit_events_by_audit_event_id(id: str | int, audit_event_id: int) -> Any`

Retrieve a group audit event.

`GET /api/v4/groups/{id}/audit_events/{audit_event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_saml_users(id: str | int, username: str | None = None, search: str | None = None, active: bool | None = None, blocked: bool | None = None, created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all SAML users.

`GET /api/v4/groups/{id}/saml_users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_provisioned_users(id: str | int, username: str | None = None, search: str | None = None, active: bool | None = None, blocked: bool | None = None, created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all provisioned users.

`GET /api/v4/groups/{id}/provisioned_users`

- Flags: read-only
- A step that uses it is safe: yes
