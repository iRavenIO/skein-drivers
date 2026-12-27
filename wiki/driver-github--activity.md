# Driver `github`: activity

[All groups](driver-github.md)

## Capabilities

### `activity_list_public_events(per_page: int | None = None, page: int | None = None) -> Any`

List public events.

`GET /events`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_get_feeds() -> Any`

Get feeds.

`GET /feeds`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_public_events_for_repo_network(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List public events for a network of repositories.

`GET /networks/{owner}/{repo}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_notifications_for_authenticated_user(all: bool | None = None, is_done: bool | None = None, participating: bool | None = None, since: str | None = None, before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List notifications for the authenticated user.

`GET /notifications`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_mark_notifications_as_read(body: dict[str, typing.Any] | None = None) -> Any`

Mark notifications as read.

`PUT /notifications`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `activity_get_thread(thread_id: int) -> Any`

Get a thread.

`GET /notifications/threads/{thread_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_mark_thread_as_read(thread_id: int) -> Any`

Mark a thread as read.

`PATCH /notifications/threads/{thread_id}`

- Flags: neither
- A step that uses it is safe: no

### `activity_mark_thread_as_done(thread_id: int) -> Any`

Mark a thread as done.

`DELETE /notifications/threads/{thread_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_get_thread_subscription_for_authenticated_user(thread_id: int) -> Any`

Get a thread subscription for the authenticated user.

`GET /notifications/threads/{thread_id}/subscription`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_set_thread_subscription(thread_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Set a thread subscription.

`PUT /notifications/threads/{thread_id}/subscription`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_delete_thread_subscription(thread_id: int) -> Any`

Delete a thread subscription.

`DELETE /notifications/threads/{thread_id}/subscription`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_list_public_org_events(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List public organization events.

`GET /orgs/{org}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_repo_events(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository events.

`GET /repos/{owner}/{repo}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_repo_notifications_for_authenticated_user(owner: str, repo: str, all: bool | None = None, is_done: bool | None = None, participating: bool | None = None, since: str | None = None, before: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repository notifications for the authenticated user.

`GET /repos/{owner}/{repo}/notifications`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_mark_repo_notifications_as_read(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Mark repository notifications as read.

`PUT /repos/{owner}/{repo}/notifications`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `activity_list_stargazers_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List stargazers.

`GET /repos/{owner}/{repo}/stargazers`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_get_stargazer_count_for_repo(owner: str, repo: str) -> Any`

Get stargazer count.

`GET /repos/{owner}/{repo}/stargazers/count`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_get_stargazer_history_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

Get repository star history.

`GET /repos/{owner}/{repo}/stargazers/history`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_watchers_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List watchers.

`GET /repos/{owner}/{repo}/subscribers`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_get_repo_subscription(owner: str, repo: str) -> Any`

Get a repository subscription.

`GET /repos/{owner}/{repo}/subscription`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_set_repo_subscription(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Set a repository subscription.

`PUT /repos/{owner}/{repo}/subscription`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_delete_repo_subscription(owner: str, repo: str) -> Any`

Delete a repository subscription.

`DELETE /repos/{owner}/{repo}/subscription`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_list_repos_starred_by_authenticated_user(sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repositories starred by the authenticated user.

`GET /user/starred`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_check_repo_is_starred_by_authenticated_user(owner: str, repo: str) -> Any`

Check if a repository is starred by the authenticated user.

`GET /user/starred/{owner}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_star_repo_for_authenticated_user(owner: str, repo: str) -> Any`

Star a repository for the authenticated user.

`PUT /user/starred/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_unstar_repo_for_authenticated_user(owner: str, repo: str) -> Any`

Unstar a repository for the authenticated user.

`DELETE /user/starred/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `activity_list_watched_repos_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List repositories watched by the authenticated user.

`GET /user/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_events_for_authenticated_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List events for the authenticated user.

`GET /users/{username}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_org_events_for_authenticated_user(username: str, org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization events for the authenticated user.

`GET /users/{username}/events/orgs/{org}`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_public_events_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List public events for a user.

`GET /users/{username}/events/public`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_received_events_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List events received by the authenticated user.

`GET /users/{username}/received_events`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_received_public_events_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List public events received by a user.

`GET /users/{username}/received_events/public`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_repos_starred_by_user(username: str, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repositories starred by a user.

`GET /users/{username}/starred`

- Flags: read-only
- A step that uses it is safe: yes

### `activity_list_repos_watched_by_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List repositories watched by a user.

`GET /users/{username}/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes
