# Driver `gitlab`: Project topics

[All groups](driver-gitlab.md)

## Capabilities

### `get_topics(search: str | None = None, without_projects: bool | None = None, organization_id: int | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all topics.

`GET /api/v4/topics`

- Flags: read-only
- A step that uses it is safe: yes

### `post_topics(body: dict[str, typing.Any]) -> Any`

Create a project topic.

`POST /api/v4/topics`

- Flags: neither
- A step that uses it is safe: no

### `get_topics_by_id(id: int) -> Any`

Retrieve a topic.

`GET /api/v4/topics/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_topics_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a project topic.

`PUT /api/v4/topics/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_topics_by_id(id: int) -> Any`

Delete a project topic.

`DELETE /api/v4/topics/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_topics_merge(body: dict[str, typing.Any]) -> Any`

Merge topics.

`POST /api/v4/topics/merge`

- Flags: neither
- A step that uses it is safe: no
