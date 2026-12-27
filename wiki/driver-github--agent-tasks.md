# Driver `github`: agent-tasks

[All groups](driver-github.md)

## Capabilities

### `agent_tasks_list_tasks_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None, sort: str | None = None, direction: str | None = None, state: str | None = None, is_archived: bool | None = None, since: str | None = None, creator_id: list[int] | None = None) -> Any`

List tasks for repository.

`GET /agents/repos/{owner}/{repo}/tasks`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_tasks_create_task_in_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Start a task.

`POST /agents/repos/{owner}/{repo}/tasks`

- Flags: neither
- A step that uses it is safe: no

### `agent_tasks_get_task_by_repo_and_id(owner: str, repo: str, task_id: str) -> Any`

Get a task by repo.

`GET /agents/repos/{owner}/{repo}/tasks/{task_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_tasks_list_tasks(per_page: int | None = None, page: int | None = None, sort: str | None = None, direction: str | None = None, state: str | None = None, is_archived: bool | None = None, since: str | None = None) -> Any`

List tasks.

`GET /agents/tasks`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_tasks_get_task_by_id(task_id: str) -> Any`

Get a task by ID.

`GET /agents/tasks/{task_id}`

- Flags: read-only
- A step that uses it is safe: yes
