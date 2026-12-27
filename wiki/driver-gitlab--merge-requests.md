# Driver `gitlab`: Merge requests

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_merge_requests_blocks(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all dependencies for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/blocks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_blocks(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a merge request dependency.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/blocks`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_blocks_by_block_id(id: str | int, merge_request_iid: int, block_id: int) -> Any`

Retrieve a merge request dependency.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/blocks/{block_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_merge_requests_blocks_by_block_id(id: str | int, merge_request_iid: int, block_id: int) -> Any`

Remove a merge request dependency.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}/blocks/{block_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_blockees(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

Retrieve blocked merge requests.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/blockees`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_versions(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

Retrieve merge request diff versions.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_versions_by_version_id(id: str | int, merge_request_iid: int, version_id: int, unidiff: bool | None = None) -> Any`

Retrieve a merge request diff version.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/versions/{version_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_merge_requests(author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, reviewer_username: str | None = None, labels: list[str] | None = None, milestone: str | None = None, my_reaction_emoji: str | None = None, reviewer_id: int | str | None = None, state: str | None = None, order_by: str | None = None, sort: str | None = None, with_labels_details: bool | None = None, with_merge_status_recheck: bool | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, merged_after: str | None = None, merged_before: str | None = None, view: str | None = None, scope: str | None = None, source_branch: str | None = None, source_project_id: int | None = None, target_branch: str | None = None, search: str | None = None, in_: str | None = None, wip: str | None = None, draft: bool | None = None, not_: dict[str, typing.Any] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | str | None = None, not_assignee_username: list[str] | None = None, not_reviewer_username: str | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_my_reaction_emoji: str | None = None, not_reviewer_id: int | None = None, deployed_before: str | None = None, deployed_after: str | None = None, environment: str | None = None, merge_user_id: int | None = None, merge_user_username: str | None = None, approver_ids: str | list[typing.Any] | None = None, approved_by_ids: str | list[typing.Any] | None = None, approved_by_usernames: str | list[typing.Any] | None = None, page: int | None = None, per_page: int | None = None, non_archived: bool | None = None) -> Any`

List all merge requests.

`GET /api/v4/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_merge_requests(id: str, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, reviewer_username: str | None = None, labels: list[str] | None = None, milestone: str | None = None, my_reaction_emoji: str | None = None, reviewer_id: int | str | None = None, state: str | None = None, order_by: str | None = None, sort: str | None = None, with_labels_details: bool | None = None, with_merge_status_recheck: bool | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, merged_after: str | None = None, merged_before: str | None = None, view: str | None = None, scope: str | None = None, source_branch: str | None = None, source_project_id: int | None = None, target_branch: str | None = None, search: str | None = None, in_: str | None = None, wip: str | None = None, draft: bool | None = None, not_: dict[str, typing.Any] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | str | None = None, not_assignee_username: list[str] | None = None, not_reviewer_username: str | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_my_reaction_emoji: str | None = None, not_reviewer_id: int | None = None, deployed_before: str | None = None, deployed_after: str | None = None, environment: str | None = None, merge_user_id: int | None = None, merge_user_username: str | None = None, approver_ids: str | list[typing.Any] | None = None, approved_by_ids: str | list[typing.Any] | None = None, approved_by_usernames: str | list[typing.Any] | None = None, page: int | None = None, per_page: int | None = None, non_archived: bool | None = None) -> Any`

List all group merge requests.

`GET /api/v4/groups/{id}/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_time_estimate(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Set the estimated time for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/time_estimate`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_reset_time_estimate(id: str | int, merge_request_iid: int) -> Any`

Reset the estimated time for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/reset_time_estimate`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_add_spent_time(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Add spent time for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/add_spent_time`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_reset_spent_time(id: str | int, merge_request_iid: int) -> Any`

Reset spent time for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/reset_spent_time`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_time_stats(id: str | int, merge_request_iid: int) -> Any`

Retrieve time tracking stats for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/time_stats`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests(id: str | int, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, reviewer_username: str | None = None, labels: list[str] | None = None, milestone: str | None = None, my_reaction_emoji: str | None = None, reviewer_id: int | str | None = None, state: str | None = None, order_by: str | None = None, sort: str | None = None, with_labels_details: bool | None = None, with_merge_status_recheck: bool | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, merged_after: str | None = None, merged_before: str | None = None, view: str | None = None, scope: str | None = None, source_branch: str | None = None, source_project_id: int | None = None, target_branch: str | None = None, search: str | None = None, in_: str | None = None, wip: str | None = None, draft: bool | None = None, not_: dict[str, typing.Any] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | str | None = None, not_assignee_username: list[str] | None = None, not_reviewer_username: str | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_my_reaction_emoji: str | None = None, not_reviewer_id: int | None = None, deployed_before: str | None = None, deployed_after: str | None = None, environment: str | None = None, merge_user_id: int | None = None, merge_user_username: str | None = None, approver_ids: str | list[typing.Any] | None = None, approved_by_ids: str | list[typing.Any] | None = None, approved_by_usernames: str | list[typing.Any] | None = None, page: int | None = None, per_page: int | None = None, iids: list[int] | None = None) -> Any`

List all project merge requests.

`GET /api/v4/projects/{id}/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a merge request.

`POST /api/v4/projects/{id}/merge_requests`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_merge_requests_by_merge_request_iid(id: str | int, merge_request_iid: int) -> Any`

Delete a merge request.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_by_merge_request_iid(id: str | int, merge_request_iid: int, render_html: bool | None = None, include_diverged_commits_count: bool | None = None, include_rebase_in_progress: bool | None = None) -> Any`

Retrieve a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_requests_by_merge_request_iid(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a merge request.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_participants(id: str | int, merge_request_iid: int) -> Any`

Retrieve merge request participants.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/participants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_reviewers(id: str | int, merge_request_iid: int) -> Any`

Retrieve merge request reviewers.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_commits(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

Retrieve merge request commits.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_context_commits(id: str | int, merge_request_iid: int) -> Any`

List all context commits for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/context_commits`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_context_commits(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Create context commits for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/context_commits`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_merge_requests_context_commits(id: str | int, merge_request_iid: int, commits: list[str]) -> Any`

Delete context commits from a merge request.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}/context_commits`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_changes(id: str | int, merge_request_iid: int, unidiff: bool | None = None) -> Any`

Retrieve merge request changes. Deprecated.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/changes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_diffs(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None, unidiff: bool | None = None) -> Any`

List all merge request diffs.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/diffs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_raw_diffs(id: str | int, merge_request_iid: int) -> Any`

Retrieve merge request raw diffs.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/raw_diffs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_pipelines(id: str | int, merge_request_iid: int) -> Any`

List all merge request pipelines.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_pipelines(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a merge request pipeline.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/pipelines`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_merge_requests_merge(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Merge a merge request.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}/merge`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_merge_ref(id: str | int, merge_request_iid: int) -> Any`

Merge to default merge ref path.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/merge_ref`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_cancel_merge_when_pipeline_succeeds(id: str | int, merge_request_iid: int) -> Any`

Cancel merge when pipeline succeeds. Deprecated.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/cancel_merge_when_pipeline_succeeds`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_cancel_auto_merge(id: str | int, merge_request_iid: int) -> Any`

Cancel auto merge.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/cancel_auto_merge`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_merge_requests_rebase(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Rebase a merge request.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}/rebase`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_closes_issues(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all issues that close on merge.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/closes_issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_related_issues(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all issues related to the merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/related_issues`

- Flags: read-only
- A step that uses it is safe: yes
