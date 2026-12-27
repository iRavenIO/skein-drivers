# Driver `gitlab`: Projects

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_ai_agent_sessions(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an external agent session.

`POST /api/v4/projects/{id}/ai_agent/sessions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_ai_agent_sessions(id: str | int, agent_type: str | None = None, status: str | None = None, created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List external agent sessions for a project.

`GET /api/v4/projects/{id}/ai_agent/sessions`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_ai_agent_sessions_by_session_id(id: str | int, session_id: int, body: dict[str, typing.Any]) -> Any`

Complete or fail an external agent session.

`PATCH /api/v4/projects/{id}/ai_agent/sessions/{session_id}`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ai_agent_identities(id: str | int, body: dict[str, typing.Any]) -> Any`

Register an external agent identity.

`POST /api/v4/projects/{id}/ai_agent/identities`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ai_agent_audit_events(id: str | int, body: dict[str, typing.Any]) -> Any`

Ingest external agent audit events.

`POST /api/v4/projects/{id}/ai_agent/audit_events`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_security_settings(id: str | int) -> Any`

List all project security settings.

`GET /api/v4/projects/{id}/security_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_security_settings(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update project security settings.

`PUT /api/v4/projects/{id}/security_settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_terraform_state_protection_rules(id: str | int) -> Any`

List all Terraform state protection rules for a project.

`GET /api/v4/projects/{id}/terraform/state_protection_rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_terraform_state_protection_rules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a Terraform state protection rule for a project.

`POST /api/v4/projects/{id}/terraform/state_protection_rules`

- Flags: neither
- A step that uses it is safe: no

### `patch_projects_terraform_state_protection_rules_by_terraform_state_protection_rule_id(id: str | int, terraform_state_protection_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a Terraform state protection rule for a project.

`PATCH /api/v4/projects/{id}/terraform/state_protection_rules/{terraform_state_protection_rule_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_terraform_state_protection_rules_by_terraform_state_protection_rule_id(id: str | int, terraform_state_protection_rule_id: int) -> Any`

Delete a Terraform state protection rule.

`DELETE /api/v4/projects/{id}/terraform/state_protection_rules/{terraform_state_protection_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_users_projects(user_id: str, order_by: str | None = None, sort: str | None = None, archived: bool | None = None, visibility: str | None = None, search: str | None = None, search_namespaces: bool | None = None, owned: bool | None = None, starred: bool | None = None, imported: bool | None = None, membership: bool | None = None, with_issues_enabled: bool | None = None, with_merge_requests_enabled: bool | None = None, with_programming_language: str | None = None, min_access_level: int | None = None, id_after: int | None = None, id_before: int | None = None, last_activity_after: str | None = None, last_activity_before: str | None = None, repository_storage: str | None = None, topic: list[str] | None = None, topic_id: int | None = None, updated_before: str | None = None, updated_after: str | None = None, include_pending_delete: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, wiki_checksum_failed: bool | None = None, repository_checksum_failed: bool | None = None, include_hidden: bool | None = None, page: int | None = None, per_page: int | None = None, simple: bool | None = None, statistics: bool | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all personal projects for a user.

`GET /api/v4/users/{user_id}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_contributed_projects(user_id: str, order_by: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None, simple: bool | None = None) -> Any`

List all projects contributions for a user.

`GET /api/v4/users/{user_id}/contributed_projects`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_starred_projects(user_id: str, order_by: str | None = None, sort: str | None = None, archived: bool | None = None, visibility: str | None = None, search: str | None = None, search_namespaces: bool | None = None, owned: bool | None = None, starred: bool | None = None, imported: bool | None = None, membership: bool | None = None, with_issues_enabled: bool | None = None, with_merge_requests_enabled: bool | None = None, with_programming_language: str | None = None, min_access_level: int | None = None, id_after: int | None = None, id_before: int | None = None, last_activity_after: str | None = None, last_activity_before: str | None = None, repository_storage: str | None = None, topic: list[str] | None = None, topic_id: int | None = None, updated_before: str | None = None, updated_after: str | None = None, include_pending_delete: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, wiki_checksum_failed: bool | None = None, repository_checksum_failed: bool | None = None, include_hidden: bool | None = None, page: int | None = None, per_page: int | None = None, simple: bool | None = None, statistics: bool | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all projects starred by a user.

`GET /api/v4/users/{user_id}/starred_projects`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_restore(id: str | int) -> Any`

Restore a project marked for deletion.

`POST /api/v4/projects/{id}/restore`

- Flags: neither
- A step that uses it is safe: no

### `get_projects(order_by: str | None = None, sort: str | None = None, archived: bool | None = None, visibility: str | None = None, search: str | None = None, search_namespaces: bool | None = None, owned: bool | None = None, starred: bool | None = None, imported: bool | None = None, membership: bool | None = None, with_issues_enabled: bool | None = None, with_merge_requests_enabled: bool | None = None, with_programming_language: str | None = None, min_access_level: int | None = None, id_after: int | None = None, id_before: int | None = None, last_activity_after: str | None = None, last_activity_before: str | None = None, repository_storage: str | None = None, topic: list[str] | None = None, topic_id: int | None = None, updated_before: str | None = None, updated_after: str | None = None, include_pending_delete: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, wiki_checksum_failed: bool | None = None, repository_checksum_failed: bool | None = None, include_hidden: bool | None = None, page: int | None = None, per_page: int | None = None, simple: bool | None = None, statistics: bool | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all projects.

`GET /api/v4/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects(body: dict[str, typing.Any] | None = None) -> Any`

Create a project.

`POST /api/v4/projects`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_user_by_user_id(user_id: int, body: dict[str, typing.Any]) -> Any`

Create a project for a user.

`POST /api/v4/projects/user/{user_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_share_locations(id: int, search: str | None = None) -> Any`

List all groups available to invite to a project.

`GET /api/v4/projects/{id}/share_locations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_by_id(id: str | int, statistics: bool | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None, license: bool | None = None) -> Any`

Retrieve a project.

`GET /api/v4/projects/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_by_id(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update a project.

`PUT /api/v4/projects/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_by_id(id: str | int) -> Any`

Delete a project.

`DELETE /api/v4/projects/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_fork(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a fork of a project.

`POST /api/v4/projects/{id}/fork`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_fork(id: str | int) -> Any`

Delete a fork relationship.

`DELETE /api/v4/projects/{id}/fork`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_forks(id: str | int, order_by: str | None = None, sort: str | None = None, archived: bool | None = None, visibility: str | None = None, search: str | None = None, search_namespaces: bool | None = None, owned: bool | None = None, starred: bool | None = None, imported: bool | None = None, membership: bool | None = None, with_issues_enabled: bool | None = None, with_merge_requests_enabled: bool | None = None, with_programming_language: str | None = None, min_access_level: int | None = None, id_after: int | None = None, id_before: int | None = None, last_activity_after: str | None = None, last_activity_before: str | None = None, repository_storage: str | None = None, topic: list[str] | None = None, topic_id: int | None = None, updated_before: str | None = None, updated_after: str | None = None, include_pending_delete: bool | None = None, marked_for_deletion_on: str | None = None, active: bool | None = None, wiki_checksum_failed: bool | None = None, repository_checksum_failed: bool | None = None, include_hidden: bool | None = None, page: int | None = None, per_page: int | None = None, simple: bool | None = None, statistics: bool | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all forks of a project.

`GET /api/v4/projects/{id}/forks`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pages_access(id: str | int) -> Any`

Verify Pages access to a project.

`GET /api/v4/projects/{id}/pages_access`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_archive(id: str | int) -> Any`

Archive a project.

`POST /api/v4/projects/{id}/archive`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_unarchive(id: str | int) -> Any`

Unarchive a project.

`POST /api/v4/projects/{id}/unarchive`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_star(id: str | int) -> Any`

Star a project.

`POST /api/v4/projects/{id}/star`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_unstar(id: str | int) -> Any`

Unstar a project.

`POST /api/v4/projects/{id}/unstar`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_starrers(id: str | int, search: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all users who starred a project.

`GET /api/v4/projects/{id}/starrers`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_languages(id: str | int) -> Any`

Retrieve programming language usage information.

`GET /api/v4/projects/{id}/languages`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_fork_by_forked_from_id(id: str | int, forked_from_id: str) -> Any`

Create a fork relationship.

`POST /api/v4/projects/{id}/fork/{forked_from_id}`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_share(id: str | int, body: dict[str, typing.Any]) -> Any`

Share a project with a group.

`POST /api/v4/projects/{id}/share`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_share_by_group_id(id: str | int, group_id: int) -> Any`

Delete a shared project link in a group.

`DELETE /api/v4/projects/{id}/share/{group_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_import_project_members_by_project_id(id: str | int, project_id: int) -> Any`

Import members.

`POST /api/v4/projects/{id}/import_project_members/{project_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_users(id: str | int, search: str | None = None, skip_users: list[int] | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all members of a project.

`GET /api/v4/projects/{id}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_groups(id: str | int, search: str | None = None, skip_groups: list[int] | None = None, with_shared: bool | None = None, shared_visible_only: bool | None = None, shared_min_access_level: int | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all ancestor groups.

`GET /api/v4/projects/{id}/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_invited_groups(id: str | int, relation: list[str] | None = None, search: str | None = None, min_access_level: int | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

List all invited groups in a project.

`GET /api/v4/projects/{id}/invited_groups`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_housekeeping(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Start the housekeeping task for a project.

`POST /api/v4/projects/{id}/housekeeping`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_repository_size(id: str | int) -> Any`

Start a task to recalculate repository size for a project.

`POST /api/v4/projects/{id}/repository_size`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_transfer(id: str | int, body: dict[str, typing.Any]) -> Any`

Transfer a project to another namespace.

`PUT /api/v4/projects/{id}/transfer`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_transfer_locations(id: str | int, search: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all transferable namespaces for a project.

`GET /api/v4/projects/{id}/transfer_locations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_storage(id: str) -> Any`

Retrieve the path to repository storage.

`GET /api/v4/projects/{id}/storage`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_audit_events(id: str | int, created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project audit events.

`GET /api/v4/projects/{id}/audit_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_audit_events_by_audit_event_id(id: str | int, audit_event_id: int) -> Any`

Retrieve a project audit event.

`GET /api/v4/projects/{id}/audit_events/{audit_event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_statistics(id: str | int) -> Any`

Retrieve the statistics of the last 30 days.

`GET /api/v4/projects/{id}/statistics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_protection_rules(id: str | int) -> Any`

List all package protection rules.

`GET /api/v4/projects/{id}/packages/protection/rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_protection_rules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a package protection rule.

`POST /api/v4/projects/{id}/packages/protection/rules`

- Flags: neither
- A step that uses it is safe: no

### `patch_projects_packages_protection_rules_by_package_protection_rule_id(id: str | int, package_protection_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a package protection rule.

`PATCH /api/v4/projects/{id}/packages/protection/rules/{package_protection_rule_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_packages_protection_rules_by_package_protection_rule_id(id: str | int, package_protection_rule_id: int) -> Any`

Delete a package protection rule.

`DELETE /api/v4/projects/{id}/packages/protection/rules/{package_protection_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_registry_protection_tag_rules(id: str | int) -> Any`

List all container registry protection tag rules.

`GET /api/v4/projects/{id}/registry/protection/tag/rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_registry_protection_tag_rules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a container registry protection tag rule.

`POST /api/v4/projects/{id}/registry/protection/tag/rules`

- Flags: neither
- A step that uses it is safe: no

### `patch_projects_registry_protection_tag_rules_by_protection_rule_id(id: str | int, protection_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a container registry protection tag rule.

`PATCH /api/v4/projects/{id}/registry/protection/tag/rules/{protection_rule_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_registry_protection_tag_rules_by_protection_rule_id(id: str | int, protection_rule_id: int) -> Any`

Delete a container registry protection tag rule.

`DELETE /api/v4/projects/{id}/registry/protection/tag/rules/{protection_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_registry_protection_repository_rules(id: str | int) -> Any`

List all container repository protection rules.

`GET /api/v4/projects/{id}/registry/protection/repository/rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_registry_protection_repository_rules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a container repository protection rule.

`POST /api/v4/projects/{id}/registry/protection/repository/rules`

- Flags: neither
- A step that uses it is safe: no

### `patch_projects_registry_protection_repository_rules_by_protection_rule_id(id: str | int, protection_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a container repository protection rule.

`PATCH /api/v4/projects/{id}/registry/protection/repository/rules/{protection_rule_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_registry_protection_repository_rules_by_protection_rule_id(id: str | int, protection_rule_id: int) -> Any`

Delete a container repository protection rule.

`DELETE /api/v4/projects/{id}/registry/protection/repository/rules/{protection_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_create_ci_config(id: str | int) -> Any`

Create a CI configuration merge request.

`POST /api/v4/projects/{id}/create_ci_config`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_uploads_authorize(id: str | int) -> Any`

Workhorse authorize the file upload.

`POST /api/v4/projects/{id}/uploads/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_uploads(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an upload.

`POST /api/v4/projects/{id}/uploads`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_uploads(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all uploads.

`GET /api/v4/projects/{id}/uploads`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_uploads_by_upload_id(id: str | int, upload_id: int) -> Any`

Download an uploaded file by ID.

`GET /api/v4/projects/{id}/uploads/{upload_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_uploads_by_upload_id(id: str | int, upload_id: int) -> Any`

Delete an uploaded file by ID.

`DELETE /api/v4/projects/{id}/uploads/{upload_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_uploads_by_filename(id: str | int, secret: str, filename: str) -> Any`

Download an uploaded file by secret and filename.

`GET /api/v4/projects/{id}/uploads/{secret}/{filename}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_uploads_by_filename(id: str | int, secret: str, filename: str) -> Any`

Delete an uploaded file by secret and filename.

`DELETE /api/v4/projects/{id}/uploads/{secret}/{filename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_issues(id: str | int, with_labels_details: bool | None = None, state: str | None = None, closed_by_id: int | None = None, order_by: str | None = None, sort: str | None = None, due_date: str | None = None, issue_type: str | None = None, labels: list[str] | None = None, milestone: str | None = None, milestone_id: str | None = None, iids: list[int] | None = None, search: str | None = None, in_: str | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_milestone_id: str | None = None, not_iids: list[int] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | None = None, not_assignee_username: list[str] | None = None, not_weight: int | None = None, not_iteration_id: int | str | None = None, not_iteration_title: str | None = None, scope: str | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, weight: int | str | None = None, epic_id: int | str | None = None, health_status: str | None = None, iteration_id: int | str | None = None, iteration_title: str | None = None, page: int | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List all project issues.

`GET /api/v4/projects/{id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an issue.

`POST /api/v4/projects/{id}/issues`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_statistics(id: str | int, labels: list[str] | None = None, milestone: str | None = None, milestone_id: str | None = None, iids: list[int] | None = None, search: str | None = None, in_: str | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_milestone_id: str | None = None, not_iids: list[int] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | None = None, not_assignee_username: list[str] | None = None, not_weight: int | None = None, not_iteration_id: int | str | None = None, not_iteration_title: str | None = None, scope: str | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, weight: int | str | None = None, epic_id: int | str | None = None, health_status: str | None = None, iteration_id: int | str | None = None, iteration_title: str | None = None) -> Any`

Retrieve issues statistics for a project.

`GET /api/v4/projects/{id}/issues_statistics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_by_issue_iid(id: str | int, issue_iid: int) -> Any`

Retrieve a project issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_issues_by_issue_iid(id: str | int, issue_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an issue.

`PUT /api/v4/projects/{id}/issues/{issue_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_issues_by_issue_iid(id: str | int, issue_iid: int) -> Any`

Delete an issue.

`DELETE /api/v4/projects/{id}/issues/{issue_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_issues_reorder(id: str | int, issue_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update the order of an issue.

`PUT /api/v4/projects/{id}/issues/{issue_iid}/reorder`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_issues_move(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Move an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/move`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_clone(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Clone an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/clone`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_closed_by(id: str | int, issue_iid: int) -> Any`

List all merge requests that close an issue on merge.

`GET /api/v4/projects/{id}/issues/{issue_iid}/closed_by`

- Flags: read-only
- A step that uses it is safe: yes
