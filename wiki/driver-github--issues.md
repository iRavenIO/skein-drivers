# Driver `github`: issues

[All groups](driver-github.md)

## Capabilities

### `issues_list(filter: str | None = None, state: str | None = None, labels: str | None = None, sort: str | None = None, direction: str | None = None, since: str | None = None, collab: bool | None = None, orgs: bool | None = None, owned: bool | None = None, pulls: bool | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List issues assigned to the authenticated user.

`GET /issues`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_for_org(org: str, filter: str | None = None, state: str | None = None, labels: str | None = None, type: str | None = None, sort: str | None = None, direction: str | None = None, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List organization issues assigned to the authenticated user.

`GET /orgs/{org}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_assignees(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List assignees.

`GET /repos/{owner}/{repo}/assignees`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_check_user_can_be_assigned(owner: str, repo: str, assignee: str) -> Any`

Check if a user can be assigned.

`GET /repos/{owner}/{repo}/assignees/{assignee}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_for_repo(owner: str, repo: str, milestone: str | None = None, state: str | None = None, assignee: str | None = None, type: str | None = None, creator: str | None = None, mentioned: str | None = None, issue_field_values: str | None = None, labels: str | None = None, sort: str | None = None, direction: str | None = None, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repository issues.

`GET /repos/{owner}/{repo}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_create(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create an issue.

`POST /repos/{owner}/{repo}/issues`

- Flags: neither
- A step that uses it is safe: no

### `issues_list_comments_for_repo(owner: str, repo: str, sort: str | None = None, direction: str | None = None, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List issue comments for a repository.

`GET /repos/{owner}/{repo}/issues/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_get_comment(owner: str, repo: str, comment_id: int) -> Any`

Get an issue comment.

`GET /repos/{owner}/{repo}/issues/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_update_comment(owner: str, repo: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update an issue comment.

`PATCH /repos/{owner}/{repo}/issues/comments/{comment_id}`

- Flags: neither
- A step that uses it is safe: no

### `issues_delete_comment(owner: str, repo: str, comment_id: int) -> Any`

Delete an issue comment.

`DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_pin_comment(owner: str, repo: str, comment_id: int) -> Any`

Pin an issue comment.

`PUT /repos/{owner}/{repo}/issues/comments/{comment_id}/pin`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_unpin_comment(owner: str, repo: str, comment_id: int) -> Any`

Unpin an issue comment.

`DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}/pin`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_list_events_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List issue events for a repository.

`GET /repos/{owner}/{repo}/issues/events`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_get_event(owner: str, repo: str, event_id: int) -> Any`

Get an issue event.

`GET /repos/{owner}/{repo}/issues/events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_get(owner: str, repo: str, issue_number: int) -> Any`

Get an issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_update(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an issue.

`PATCH /repos/{owner}/{repo}/issues/{issue_number}`

- Flags: neither
- A step that uses it is safe: no

### `issues_list_issue_artifacts(owner: str, repo: str, issue_number: int, type: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List issue artifacts.

`GET /repos/{owner}/{repo}/issues/{issue_number}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_create_issue_artifact(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Create an issue artifact.

`POST /repos/{owner}/{repo}/issues/{issue_number}/artifacts`

- Flags: neither
- A step that uses it is safe: no

### `issues_get_issue_artifact(owner: str, repo: str, issue_number: int, artifact_number: int, per_page: int | None = None, page: int | None = None) -> Any`

Get an issue artifact.

`GET /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_update_issue_artifact(owner: str, repo: str, issue_number: int, artifact_number: int, body: dict[str, typing.Any]) -> Any`

Update an issue artifact.

`PATCH /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}`

- Flags: neither
- A step that uses it is safe: no

### `issues_delete_issue_artifact(owner: str, repo: str, issue_number: int, artifact_number: int) -> Any`

Delete an issue artifact.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_add_assignees(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Add assignees to an issue.

`POST /repos/{owner}/{repo}/issues/{issue_number}/assignees`

- Flags: neither
- A step that uses it is safe: no

### `issues_remove_assignees(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Remove assignees from an issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/assignees`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_check_user_can_be_assigned_to_issue(owner: str, repo: str, issue_number: int, assignee: str) -> Any`

Check if a user can be assigned to a issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/assignees/{assignee}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_comments(owner: str, repo: str, issue_number: int, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List issue comments.

`GET /repos/{owner}/{repo}/issues/{issue_number}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_create_comment(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Create an issue comment.

`POST /repos/{owner}/{repo}/issues/{issue_number}/comments`

- Flags: neither
- A step that uses it is safe: no

### `issues_list_dependencies_blocked_by(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List dependencies an issue is blocked by.

`GET /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_add_blocked_by_dependency(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Add a dependency an issue is blocked by.

`POST /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by`

- Flags: neither
- A step that uses it is safe: no

### `issues_remove_dependency_blocked_by(owner: str, repo: str, issue_number: int, issue_id: int) -> Any`

Remove dependency an issue is blocked by.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by/{issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_list_dependencies_blocking(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List dependencies an issue is blocking.

`GET /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocking`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_events(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List issue events.

`GET /repos/{owner}/{repo}/issues/{issue_number}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_issue_field_values_for_issue(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List issue field values for an issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_add_issue_field_values(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Add issue field values to an issue.

`POST /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values`

- Flags: neither
- A step that uses it is safe: no

### `issues_set_issue_field_values(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Set issue field values for an issue.

`PUT /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_delete_issue_field_value(owner: str, repo: str, issue_number: int, issue_field_id: int) -> Any`

Delete an issue field value from an issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values/{issue_field_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_list_labels_on_issue(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List labels for an issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_add_labels(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any] | list[str] | list[dict[str, typing.Any]] | None = None) -> Any`

Add labels to an issue.

`POST /repos/{owner}/{repo}/issues/{issue_number}/labels`

- Flags: neither
- A step that uses it is safe: no

### `issues_set_labels(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any] | list[str] | list[dict[str, typing.Any]] | str | None = None) -> Any`

Set labels for an issue.

`PUT /repos/{owner}/{repo}/issues/{issue_number}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_remove_all_labels(owner: str, repo: str, issue_number: int) -> Any`

Remove all labels from an issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_remove_label(owner: str, repo: str, issue_number: int, name: str) -> Any`

Remove a label from an issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_lock(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Lock an issue.

`PUT /repos/{owner}/{repo}/issues/{issue_number}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_unlock(owner: str, repo: str, issue_number: int) -> Any`

Unlock an issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_get_parent(owner: str, repo: str, issue_number: int) -> Any`

Get parent issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/parent`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_relates_to(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List issues related to an issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/relates_to`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_add_relates_to(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Add a related issue.

`POST /repos/{owner}/{repo}/issues/{issue_number}/relates_to`

- Flags: neither
- A step that uses it is safe: no

### `issues_remove_relates_to(owner: str, repo: str, issue_number: int, issue_id: int) -> Any`

Remove a related issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/relates_to/{issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_remove_sub_issue(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Remove sub-issue.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/sub_issue`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_list_sub_issues(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List sub-issues.

`GET /repos/{owner}/{repo}/issues/{issue_number}/sub_issues`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_add_sub_issue(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Add sub-issue.

`POST /repos/{owner}/{repo}/issues/{issue_number}/sub_issues`

- Flags: neither
- A step that uses it is safe: no

### `issues_reprioritize_sub_issue(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Reprioritize sub-issue.

`PATCH /repos/{owner}/{repo}/issues/{issue_number}/sub_issues/priority`

- Flags: neither
- A step that uses it is safe: no

### `issues_list_suggestions(owner: str, repo: str, issue_number: int, state: str | None = None, action: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List issue suggestions.

`GET /repos/{owner}/{repo}/issues/{issue_number}/suggestions`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_approve_suggestion(owner: str, repo: str, issue_number: int, suggestion_id: int) -> Any`

Approve an issue suggestion.

`POST /repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/approve`

- Flags: neither
- A step that uses it is safe: no

### `issues_dismiss_suggestion(owner: str, repo: str, issue_number: int, suggestion_id: int) -> Any`

Dismiss an issue suggestion.

`POST /repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/dismiss`

- Flags: neither
- A step that uses it is safe: no

### `issues_list_events_for_timeline(owner: str, repo: str, issue_number: int, per_page: int | None = None, page: int | None = None, exclude: str | None = None) -> Any`

List timeline events for an issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/timeline`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_labels_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List labels for a repository.

`GET /repos/{owner}/{repo}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_create_label(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a label.

`POST /repos/{owner}/{repo}/labels`

- Flags: neither
- A step that uses it is safe: no

### `issues_get_label(owner: str, repo: str, name: str) -> Any`

Get a label.

`GET /repos/{owner}/{repo}/labels/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_update_label(owner: str, repo: str, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a label.

`PATCH /repos/{owner}/{repo}/labels/{name}`

- Flags: neither
- A step that uses it is safe: no

### `issues_delete_label(owner: str, repo: str, name: str) -> Any`

Delete a label.

`DELETE /repos/{owner}/{repo}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_list_milestones(owner: str, repo: str, state: str | None = None, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List milestones.

`GET /repos/{owner}/{repo}/milestones`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_create_milestone(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a milestone.

`POST /repos/{owner}/{repo}/milestones`

- Flags: neither
- A step that uses it is safe: no

### `issues_get_milestone(owner: str, repo: str, milestone_number: int) -> Any`

Get a milestone.

`GET /repos/{owner}/{repo}/milestones/{milestone_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_update_milestone(owner: str, repo: str, milestone_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a milestone.

`PATCH /repos/{owner}/{repo}/milestones/{milestone_number}`

- Flags: neither
- A step that uses it is safe: no

### `issues_delete_milestone(owner: str, repo: str, milestone_number: int) -> Any`

Delete a milestone.

`DELETE /repos/{owner}/{repo}/milestones/{milestone_number}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issues_list_labels_for_milestone(owner: str, repo: str, milestone_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List labels for issues in a milestone.

`GET /repos/{owner}/{repo}/milestones/{milestone_number}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `issues_list_for_authenticated_user(filter: str | None = None, state: str | None = None, labels: str | None = None, sort: str | None = None, direction: str | None = None, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List user account issues assigned to the authenticated user.

`GET /user/issues`

- Flags: read-only
- A step that uses it is safe: yes
